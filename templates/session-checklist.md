# Session checklist

> **Channel split:**
> - **Buttondown** — operational, for subscribers: full details, calendar link, discussion recap
> - **LinkedIn** — public-facing, for discovery: short teasers that point to the landing page. Always end with a subscribe CTA.
> - **WhatsApp groups** — discovery: introduce the club, then point at the mailing list. Works well (6 subscribers from one post, Aug 2026).

## When a date is confirmed
- [ ] Add date to `sessions.md`
- [ ] Ask Claude to draft announcement email — provide date, time, venue, and Claude will generate the add-to-calendar link (Google Calendar URL, no public calendar needed)
- [ ] Send announcement in Buttondown (~3 weeks before, includes calendar link)
- [ ] Note: Buttondown automations require a paid plan, so the welcome email does NOT go out on its own. After any burst of new subscribers, manually send them the welcome + current announcement (filter by join date in Buttondown).
- [ ] Schedule reminder emails — copy in `templates/session-<n>-reminders.md`, scheduled with
      `scripts/buttondown_reminders.py` (show → draft → test → schedule). One 4 days before,
      one the evening before.
- [ ] Update landing page with date (ask Claude, then push to GitHub)
- [ ] Post on LinkedIn Page — short teaser: book title, rough date, one sentence on why it's worth reading. Link to landing page. ("We're reading X next month in Morges — subscribe to join →")
- [ ] Post in relevant WhatsApp groups — introduce the club first, then the mailing list link; stagger across groups over a few days

## At the session
- [ ] Bring book suggestions for next session
- [ ] Vote or agree on next book and next date before leaving

## After the session
- [ ] **Write down where the room actually split** — the specific disagreement,
      not just "views differed", plus one concrete idea from the book that stuck.
      Do this the same evening while it's fresh. This is the difference between a
      recap that reports and a recap people reply to; session 1's recap had to go
      out without it.
- [ ] Brief Claude on what was discussed → Claude writes post-session email
- [ ] Schedule post-session email in Buttondown (rich recap: highlights, themes, what divided the room)
- [ ] Update `sessions.md` with notes and next date
- [ ] Update landing page with next book and date (ask Claude)
- [ ] Post on LinkedIn Page — 2–3 sentence public recap with a hook (one thing that sparked debate or surprised people), then next book teaser and subscribe CTA. Not a summary of the email.
