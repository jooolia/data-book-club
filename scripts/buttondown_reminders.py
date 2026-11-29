#!/usr/bin/env python3
"""Draft, test-send and schedule the session reminder emails in Buttondown.

Copy lives in templates/session-<n>-reminders.md — that file is the source of
truth, for both the wording AND the send times. To change either, edit the
markdown and re-run. Each reminder needs a heading and a machine-readable send
line:

    ## Reminder 1: Saturday 21 November, 09:00 (4 days before)

    **Send:** 2026-11-21 09:00 Europe/Zurich

Defaults to the highest-numbered session template it finds; pass --session N to
pick another. Drafted email ids are tracked per session in
.buttondown-emails-s<n>.json, so sessions never clobber each other.

Typical flow:
    export BUTTONDOWN_API_KEY=...
    python3 scripts/buttondown_reminders.py show          # parse + print, no API calls
    python3 scripts/buttondown_reminders.py draft         # create as drafts
    python3 scripts/buttondown_reminders.py test you@x.ch # send draft copies to yourself
    python3 scripts/buttondown_reminders.py schedule      # flip drafts to scheduled
    python3 scripts/buttondown_reminders.py status        # what's queued

Buttondown's free plan has no automations, but one-off scheduled sends work.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

API = "https://api.buttondown.com/v1"
ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"

# Set by main() from --session (default: the highest-numbered template).
TEMPLATE = None
STATE = None


def pick_session(explicit=None):
    """Resolve --session N, or fall back to the highest-numbered template."""
    global TEMPLATE, STATE
    found = {}
    for path in TEMPLATES.glob("session-*-reminders.md"):
        m = re.fullmatch(r"session-(\d+)-reminders", path.stem)
        if m:
            found[int(m.group(1))] = path
    if not found:
        sys.exit(f"No session-<n>-reminders.md in {TEMPLATES}")
    n = explicit if explicit is not None else max(found)
    if n not in found:
        sys.exit(f"No template for session {n}. Have: {sorted(found)}")
    TEMPLATE = found[n]
    STATE = ROOT / f".buttondown-emails-s{n}.json"
    return n


def api_key():
    """From $BUTTONDOWN_API_KEY, or a gitignored .buttondown-key file in the repo."""
    key = os.environ.get("BUTTONDOWN_API_KEY", "").strip()
    if not key:
        keyfile = ROOT / ".buttondown-key"
        if keyfile.exists():
            key = keyfile.read_text().strip()
    if not key:
        sys.exit("No API key. Either export BUTTONDOWN_API_KEY, or put the key in "
                 f"{ROOT / '.buttondown-key'} (gitignored).")
    return key


def api(method, path, payload=None):
    key = api_key()
    req = urllib.request.Request(
        f"{API}{path}",
        method=method,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={
            "Authorization": f"Token {key}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req) as r:
            body = r.read().decode()
            return json.loads(body) if body.strip() else {}
    except urllib.error.HTTPError as e:
        # Print the real error rather than failing silently.
        sys.exit(f"{method} {path} failed: HTTP {e.code}\n{e.read().decode()}")


def parse_send_time(block, name):
    """Read the '**Send:** 2026-11-21 09:00 Europe/Zurich' line for one reminder."""
    m = re.search(r"^\*\*Send:\*\* (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) (\S+)$", block, re.M)
    if not m:
        sys.exit(f"No '**Send:** YYYY-MM-DD HH:MM Zone' line found for {name}")
    date, time, zone = m.groups()
    return datetime.fromisoformat(f"{date}T{time}").replace(tzinfo=ZoneInfo(zone))


def parse_template():
    """Pull the calendar URL and each reminder's subject, body and send time out of the markdown."""
    text = TEMPLATE.read_text()

    cal = re.search(r"^(https://calendar\.google\.com/\S+)$", text, re.M)
    cal_url = cal.group(1) if cal else ""

    emails = []
    # Each reminder runs from its "## Reminder N — ..." heading to the next "---\n\n## " or EOF.
    for block in re.split(r"^## (?=Reminder )", text, flags=re.M)[1:]:
        # A reminder ends at the next heading of any kind — the file may also
        # hold LinkedIn sections, which must never leak into an email body.
        block = re.split(r"^## ", block, flags=re.M)[0]
        # Name is "Reminder N"; the rest of the heading is human-readable and
        # free-form, so don't depend on its punctuation.
        heading = block.split("\n", 1)[0]
        m = re.match(r"Reminder \d+", heading)
        if not m:
            sys.exit(f"Can't read a reminder number from heading: {heading!r}")
        name = m.group(0)
        subject = re.search(r"^\*\*Subject:\*\* (.+)$", block, re.M)
        if not subject:
            sys.exit(f"No subject line found for {name}")
        # Body: everything after the subject line, minus the trailing footer separator.
        body = block.split(subject.group(0), 1)[1]
        parts = [b.strip() for b in re.split(r"^---\s*$", body, flags=re.M)]
        # Keep the email itself, plus a hand-written unsubscribe footer if there
        # is one. Buttondown appends its own footer, so absence is fine.
        footer = next((b for b in parts[1:] if b.startswith("You're receiving")), "")
        body = parts[0] + ("\n\n---\n" + footer if footer else "")
        body = body.replace("[link above]", f"[Add to Google Calendar]({cal_url})")
        emails.append({
            "name": name,
            "subject": subject.group(1).strip(),
            "body": body,
            "when": parse_send_time(block, name),
        })

    if not emails:
        sys.exit(f"No '## Reminder N' sections found in {TEMPLATE.name}")
    return emails


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(state):
    STATE.write_text(json.dumps(state, indent=2) + "\n")


def cmd_show():
    for e in parse_template():
        when = e["when"]
        print("=" * 70)
        print(f"{e['name']}  →  {when:%a %d %B %Y, %H:%M} {when.tzname()}"
              f"  ({when.astimezone(ZoneInfo('UTC')):%Y-%m-%dT%H:%M:%SZ})")
        print(f"Subject: {e['subject']}")
        print("-" * 70)
        print(e["body"])
        print()


def cmd_draft():
    state = load_state()
    for e in parse_template():
        if e["name"] in state:
            print(f"{e['name']}: already created ({state[e['name']]}) — skipping")
            continue
        res = api("POST", "/emails", {
            "subject": e["subject"],
            "body": e["body"],
            "status": "draft",
        })
        state[e["name"]] = res["id"]
        save_state(state)
        print(f"{e['name']}: draft created — {res['id']}")


def cmd_test(address):
    state = load_state()
    if not state:
        sys.exit("No drafts yet. Run `draft` first.")
    for name, email_id in state.items():
        api("POST", f"/emails/{email_id}/send-draft", {"recipients": [address]})
        print(f"{name}: test copy sent to {address}")


def cmd_schedule():
    state = load_state()
    if not state:
        sys.exit("No drafts yet. Run `draft` first.")
    times = {e["name"]: e["when"] for e in parse_template()}
    for name, email_id in state.items():
        if name not in times:
            print(f"{name}: no longer in the template — skipping")
            continue
        utc = times[name].astimezone(ZoneInfo("UTC"))
        api("PATCH", f"/emails/{email_id}", {
            "status": "scheduled",
            "publish_date": f"{utc:%Y-%m-%dT%H:%M:%SZ}",
        })
        print(f"{name}: scheduled for {times[name]:%a %d %B, %H:%M %Z} ({utc:%Y-%m-%dT%H:%M:%SZ})")


def cmd_status():
    state = load_state()
    if not state:
        print("Nothing created yet.")
        return
    for name, email_id in state.items():
        res = api("GET", f"/emails/{email_id}")
        print(f"{name}: status={res.get('status')} publish_date={res.get('publish_date')} "
              f"subject={res.get('subject')!r}")


if __name__ == "__main__":
    args = sys.argv[1:]
    session = None
    if "--session" in args:
        i = args.index("--session")
        try:
            session = int(args[i + 1])
        except (IndexError, ValueError):
            sys.exit("Usage: --session N")
        del args[i:i + 2]
    n = pick_session(session)
    print(f"[session {n} — {TEMPLATE.name}]\n", file=sys.stderr)

    cmd = args[0] if args else "show"
    sys.argv = ["buttondown_reminders.py"] + args
    if cmd == "show":
        cmd_show()
    elif cmd == "draft":
        cmd_draft()
    elif cmd == "test":
        if len(sys.argv) < 3:
            sys.exit("Usage: buttondown_reminders.py test your@email.ch")
        cmd_test(sys.argv[2])
    elif cmd == "schedule":
        cmd_schedule()
    elif cmd == "status":
        cmd_status()
    else:
        sys.exit(__doc__)
