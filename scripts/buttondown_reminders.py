#!/usr/bin/env python3
"""Draft, test-send and schedule the session reminder emails in Buttondown.

Copy lives in templates/session-1-reminders.md — that file is the source of
truth. This script parses it, so to change wording you edit the markdown and
re-run.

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
TEMPLATE = ROOT / "templates" / "session-1-reminders.md"
STATE = ROOT / ".buttondown-emails.json"
TZ = ZoneInfo("Europe/Zurich")

# Local send times; converted to UTC for the API.
SEND_TIMES = {
    "Reminder 1": datetime(2026, 9, 12, 9, 0, tzinfo=TZ),
    "Reminder 2": datetime(2026, 9, 15, 18, 0, tzinfo=TZ),
}


def api(method, path, payload=None):
    key = os.environ.get("BUTTONDOWN_API_KEY")
    if not key:
        sys.exit("BUTTONDOWN_API_KEY is not set. Export it and re-run.")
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


def parse_template():
    """Pull the calendar URL and each reminder's subject + body out of the markdown."""
    text = TEMPLATE.read_text()

    cal = re.search(r"^(https://calendar\.google\.com/\S+)$", text, re.M)
    cal_url = cal.group(1) if cal else ""

    emails = []
    # Each reminder runs from its "## Reminder N — ..." heading to the next "---\n\n## " or EOF.
    for block in re.split(r"^## (?=Reminder )", text, flags=re.M)[1:]:
        name = block.split("\n", 1)[0].split("—")[0].strip()
        subject = re.search(r"^\*\*Subject:\*\* (.+)$", block, re.M)
        if not subject:
            sys.exit(f"No subject line found for {name}")
        # Body: everything after the subject line, minus the trailing footer separator.
        body = block.split(subject.group(0), 1)[1]
        body = re.split(r"^---\s*$", body, flags=re.M)
        # keep the intro paragraphs + the unsubscribe footer, drop section separators
        body = (body[0].strip() + "\n\n---\n" + body[1].strip()) if len(body) > 1 else body[0].strip()
        body = body.replace("[link above]", f"[Add to Google Calendar]({cal_url})")
        emails.append({"name": name, "subject": subject.group(1).strip(), "body": body})

    if len(emails) != 2:
        sys.exit(f"Expected 2 reminders in the template, parsed {len(emails)}")
    return emails


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(state):
    STATE.write_text(json.dumps(state, indent=2) + "\n")


def cmd_show():
    for e in parse_template():
        when = SEND_TIMES[e["name"]]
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
    for name, email_id in state.items():
        utc = SEND_TIMES[name].astimezone(ZoneInfo("UTC"))
        api("PATCH", f"/emails/{email_id}", {
            "status": "scheduled",
            "publish_date": f"{utc:%Y-%m-%dT%H:%M:%SZ}",
        })
        print(f"{name}: scheduled for {SEND_TIMES[name]:%a %d %B, %H:%M %Z} ({utc:%Y-%m-%dT%H:%M:%SZ})")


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
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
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
