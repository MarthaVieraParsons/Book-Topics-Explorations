---
name: magazine-handoff
description: Start, resume or hand off an issue of Martha's magazine (MVP Living, Your Next Chapter), and build its Around Town page. That means researching what is happening in Quail Creek, Green Valley, Sahuarita and nearby during the issue's month, checking each event against the organizer's own page, giving every event a working link, and printing a large-print review copy for Martha to mark up. Use this whenever Martha mentions the magazine handoff, HANDOFF-Start-Here, picking a magazine issue back up in a new session, the next issue, Around Town, local events or "what's going on" for a month in the magazine, an events page with links, or wants magazine copy printed in large print, even if she never names the skill.
---

# Magazine handoff and Around Town

Two jobs, and they belong together because the handoff file is the only memory a new session has, and the events page is the one page that goes stale. A wrong date or a dead link sends a reader to the wrong place, and the reader has Martha's name on the page in front of them.

Everything here is a draft. Martha approves copy before anything is rendered (Human Gate 2 in the existing handoff), and nothing goes out under her name without her yes.

## Read first, every time

1. The issue folder: `Agent-OS/07-Marketing/Magazine/YYYY-MM-Issue-N/`. Read `HANDOFF-Start-Here.md`, then `decisions.txt` and `issue.json` in the workspace folder inside it.
2. The four rules in `.claude/rules/`: Buyers spelling and the pamphlet, approved images only, numbers from one source (and take the other side before agreeing), and Martha's profile.
3. `Agent-OS/11-Brand-System/07-Voice-Rules.md` (banned phrases, no em-dashes) and `12-Compliance.md` (Fair Housing wording).
4. Today's date. A handoff written weeks ago may name dates that have passed. Check each one against today before repeating it.

## Job 1: write or refresh the handoff

Use `references/handoff-template.md`. It keeps the shape of the existing file (Decided, Done, Rules for this job, Next steps) and adds the two sections that were missing last time: dates that are now stale, and open questions for Martha.

- Keep it to facts a new session cannot get anywhere else: what Martha decided and when, what is approved, what is waiting on her, what the next three steps are.
- Point to the rule files instead of retyping them. If a number must appear (a market count, a date), copy it with its source and pull date, per the numbers rule.
- Say what changed since the last handoff, and fix anything that is no longer true. The 2026-09-30 handoff still says "target release mid-October" and that date has passed, which is the kind of thing this step exists to catch.

## Job 2: Around Town (research, check, print up)

Read `references/around-town.md` before starting. It has the source list, the check list, the event record format and the page-copy rules. The steps:

1. **Fix the window.** The issue's month (from `issue.json` `issue_id`, confirmed with Martha when it disagrees with the release plan). Get the release date from her and write it at the start of `release_date` as YYYY-MM-DD. An event that ends on or before the release date is useless to readers: it is over, or it happens the day they get the issue. The print-up script moves those to a "Left out" section on its own, so keep them in the file and let Martha see what was dropped. If the release date is unknown, say so and mark early-month events "may be past".
2. **Discover.** Search broadly for events in Quail Creek, Green Valley, Sahuarita, Tubac and Madera Canyon, plus a short list of worth-the-drive events in Tucson. Listing sites are for leads only. They are often wrong: they put a Tucson event under Green Valley, and they show last year's dates as this year's. Never cite a listing site.
3. **Check each lead on the organizer's own page.** Confirm date, time, place, cost, who may attend (public, members, residents) and the year. Then run the weekday check: the day of the week must match the date for this year. Run `scripts/check_links.py` on the events file as a first pass. It catches dead links and missing dates, but a pass does not replace reading the page.
4. **Record each event** in an `around-town-events-YYYY-MM.json` file in the format in the reference. Status is `confirmed` only when the organizer page was read, the link works, and `checked_on` is filled in. Everything else is `not_confirmed` or `conflict`, and it stays out of the magazine page.
5. **Print up.** Run `scripts/build_around_town_docx.py <events.json> <out.docx>`. It makes the large-print review copy (Arial 20pt and up, one event per block, full link written out, a Use / Skip box for Martha). Convert it to PDF with LibreOffice and look at page one before sending, so you know it reads cleanly.
6. **After Martha marks it up,** write the page copy for the events she kept, using the rules in the reference. Add each kept event to the fact-check and links ledgers if the issue has them, or keep the `checked_on` and `checked_at` fields in the events file as the record and say so.

If the organizer sites cannot be reached from the session (the network policy blocks them in cloud sessions unless the host is allowed), stop at step 2. Report which hosts are blocked and leave every event `not_confirmed`. Do not fill the gap from memory or from listing-site text. An honest "not confirmed" list is more useful to Martha than a tidy page she cannot trust.

## Where to save

```
Agent-OS/07-Marketing/Magazine/YYYY-MM-Issue-N/Around-Town/
  around-town-events-YYYY-MM.json
  Around-Town-<Month>-<Year>-DRAFT-Large-Print.docx
```

Martha reads review copies as .docx in large print, never .md. When running on her own computer, also copy the .docx to Desktop and Downloads, as the handoff says. In a cloud session those folders are not reachable, so give the repo path and send the file with the file tool if one is available.

## What to tell Martha

Keep it short and plain. Lead with how many events are confirmed out of how many found, then what you need from her. When she has named a number of something ("four recipes"), count what is on file and tell her both numbers if they differ. Per the "take the other side" rule, add where she may be wrong. Typical points: the release date has moved and early-month events are gone; an event is a members-only or residents-only affair and printing it invites people who cannot attend; a December item needs a December date she has not seen. Then give one recommendation.

Never describe an unconfirmed event as if it were settled.
