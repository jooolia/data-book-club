# Session 2: reminder emails & LinkedIn posts

Session 2 · Wednesday 25 November 2026, 19:30
Central Station, Promenade de Castellane 13, 1110 Morges
*Data Inspired* by Sebastian Wernicke

**Add-to-calendar link** (Google Calendar, Europe/Zurich, 19:30–21:30):

https://calendar.google.com/calendar/render?action=TEMPLATE&text=Data+Book+Club+Session+2%3A+Data+Inspired&dates=20261125T193000%2F20261125T213000&ctz=Europe%2FZurich&location=Central+Station%2C+Promenade+de+Castellane+13%2C+1110+Morges&details=Data+Book+Club%2C+session+2%3A+Data+Inspired+by+Sebastian+Wernicke.%0A%0ANo+pressure+to+have+finished+every+chapter.%0A%0Ahttps%3A%2F%2Fjooolia.github.io%2Fdata-book-club%2F

## Schedule at a glance

| When | Channel | What | Done|
|---|---|---|---|
| Wed 23 Sep, 09:00 | Buttondown | Recap + announcement (`session-1-recap.md`) | yes|
| Wed 23 Sep | LinkedIn | Recap post (`session-1-recap.md`, post 1) | yes|
| Fri 25 Sep | LinkedIn | Next-book post (`session-1-recap.md`, post 2) | scheduled|

| **Oct 20th , 09:00** | **Buttondown** | **Reminder 1: time to get the book (25 days out)** | scheduled|
| Wed 4 Nov | LinkedIn | Post A: three weeks out | |
| **Sat 21 Nov, 09:00** | **Buttondown** | **Reminder 2: next Wednesday (4 days out)** | scheduled|
| Wed 18 Nov | LinkedIn | Post B: one week to go || 
| **Tue 24 Nov, 18:00** | **Buttondown** | **Reminder 3: tomorrow** | scheduled |
| Wed 25 Nov, 08:00 | LinkedIn | Post C: tonight ||

The three Buttondown reminders can all be drafted and scheduled now:

```
export BUTTONDOWN_API_KEY=...
python3 scripts/buttondown_reminders.py show      # parse + preview, no API calls
python3 scripts/buttondown_reminders.py draft
python3 scripts/buttondown_reminders.py test j.gustavsen@gmail.com
python3 scripts/buttondown_reminders.py schedule
```

LinkedIn has no scheduling in the script, so post those by hand, or use LinkedIn's own scheduler on the Page.

---

## Reminder 1: 20 October, 09:00 (25 days before)

**Send:** 2026-10-20 09:00 Europe/Zurich

Early on purpose: enough runway to order the book and actually read it. Doubles as the catch-up for anyone who subscribed after the September recap.

**Subject:** Time to get the book: Data Book Club, 25 November

Hi,

The next Data Book Club session is on Wednesday 25 November, and this is the "order the book now" email.

Book: Data Inspired by Sebastian Wernicke
Date: Wednesday 25 November, 19:30
Location: Central Station, Promenade de Castellane 13, 1110 Morges
(right across from the train station: https://www.centralstationmorges.ch/)

[link above]

Wernicke's premise, in his own words: "Data-driven organizations optimize what exists. Data-inspired organizations discover what's possible."

I had luck tracking it down in Switzerland at Orell Füssli and Ex Libris:

- https://www.orellfuessli.ch/shop/home/artikeldetails/A1076933738
- https://www.exlibris.ch/fr/livres/livres-anglais/sebastian-wernicke/data-inspired/id/9781647127183/

Nothing to sign up for. If you can't make this one, there'll be another in January.

See you in November,
Julia

---

## Reminder 2:  19 November, 09:00 (6 days before)

**Send:** 2026-11-19 19:30 Europe/Zurich

Same slot that worked for session 1.

**Subject:** Next Wednesday: Data Book Club, session 2

Hi,

Data Book Club is next Wednesday.

Book: Data Inspired by Sebastian Wernicke
Date: Wednesday 25 November, 19:30
Location: Central Station, Promenade de Castellane 13, 1110 Morges

[link above]

If you haven't got far in the book, that's genuinely fine. Come with whatever you got. Half a book is plenty to have opinions about, and the conversation is the point.

Last time we were five and the diverse views were super interesting, so bring the bits you didn't buy.

We'll also pick the January book, and the January date, together on the night, so bring suggestions.

See you Wednesday,
Julia

---

## Reminder 3: Tuesday 24 November, 18:00 (evening before)

**Send:** 2026-11-24 18:00 Europe/Zurich

Short on purpose. Practical details only, no re-pitching.

**Subject:** Tomorrow, 19:30, Central Station

Hi,

Quick one: Data Book Club is tomorrow evening.

19:30, Central Station, Promenade de Castellane 13, Morges.
We'll be the tables with copies of Data Inspired out on them so you can find us.

Come as you are, read as much as you read.

See you there,
Julia

---

## LinkedIn post A: Four weeks out

**Post:** Wednesday 27 October , ~08:30

---

Four weeks until the next Data Book Club in Morges, which is about the right amount of time to get through a book.

We're reading Data Inspired by Sebastian Wernicke. His premise, in his own words: "Data-driven organizations optimize what exists. Data-inspired organizations discover what's possible."

Wednesday 25 November, 19:30, Central Station Morges, right across from the train station. Available in Switzerland from Orell Füssli and Ex Libris.

Nothing to sign up for and no commitment. If this sounds of interest, please feel free to join the mailing list to get updates:
https://jooolia.github.io/data-book-club/

#DataBookClub #Morges

---

## LinkedIn post B: one week to go

**Post:** Wednesday 18 November, ~08:30

---

One week until the Data Book Club meets again: Wednesday 25 November, 19:30, Central Station Morges.

The book is Data Inspired by Sebastian Wernicke. And if you're a chapter or two in rather than finished, come anyway. Half a book is plenty to have opinions about, and the conversation is the point.

Last time we were five, we gave the book 3.5 out of 5, and the parts we disagreed on made the evening.

Nothing to sign up for. We'll be the tables with copies of the book out on them.
https://jooolia.github.io/data-book-club/

#DataBookClub #Morges

---

## LinkedIn post C: tonight

**Post:** Wednesday 25 November, ~08:00

---

Data Book Club is tonight: 19:30, Central Station Morges, right across from the train station.

Data Inspired by Sebastian Wernicke. Read as much as you read, and turn up anyway.

We'll be the tables with copies of the book out on them. 📚

https://jooolia.github.io/data-book-club/

#DataBookClub #Morges
