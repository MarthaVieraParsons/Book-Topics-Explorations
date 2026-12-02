# Around Town: sources, checks, records and page copy

## Contents
1. Where to look
2. The check list for every event
3. Event record format
4. Rules for the page copy
5. Links: digital and print

## 1. Where to look

Start with the organizer's own page. Use listing sites only to find leads.

| Area | Organizer sources (confirm the address when you open them) |
|---|---|
| Green Valley | Green Valley Recreation, `gvrec.org` (events and the "Big Event" pamphlet, published on `issuu.com/gvrcommunications`); Historic Canoa Ranch bulletins from Pima County (`content.govdelivery.com/accounts/AZPIMA`); Titan Missile Museum, `titanmissilemuseum.org`; Green Valley News community calendar; the Green Valley chamber's calendar |
| Quail Creek | The TWOQC Event Calendar and the Quail Creek Social Activities Council. The TWOQC calendar was not in the Google Calendar connector's list on 2026-11-04. Ask Martha to share it with marthasellsarizona@gmail.com or give the calendar ID. Do not guess. |
| Sahuarita | Town of Sahuarita calendar, `sahuaritaaz.gov`; Rancho Sahuarita events, `ranchosahuarita.com/events-calendar`; Sahuarita Times (issuu) |
| Tubac and Santa Cruz County | `tubacaz.com/event-list`; Santa Cruz Heritage, `santacruzheritage.org` |
| Worth the drive | Arizona-Sonora Desert Museum events page; the organizer of any Tucson festival |

Listing sites seen in a first run (thecraftmap, festivalnet, allevents, yopki, happeningnext, running.life, baselocal): treat as leads only. In that run they placed the Indigenous Arts Fair under Green Valley although the address given was the Desert Museum in Tucson, and they showed a "Sat, Nov 22" holiday market that is a 2025 date (Nov 22, 2026 is a Sunday).

In a cloud session the network policy may block organizer sites. If a fetch fails with a host-not-found error, name the host, stop, and tell Martha it needs to be added under Allowed domains in the environment's network settings.

## 2. The check list for every event

All of these must be true before status can be `confirmed`:

- The organizer's own page was read, not a listing site, and its address is in `checked_at`.
- The page shows this year, not an older one. A recurring "annual" event can show last year's page for months.
- The weekday matches the date for this year. Compute it. Do not trust it.
- Time, place and town are copied from the page. If the page gives a street address, use it.
- Cost is copied from the page. If not stated, write "Cost not stated". Never write "Free" unless the page says so.
- Who may attend is stated: open to the public, members and guests, residents only, ages. GVR events often have a member and guest price. A members-only or residents-only event is not a public invitation, so it needs Martha's decision before it goes in print.
- The link opens and goes to the specific event page, or if none exists, to the organizer's events page and the record says so.
- `checked_on` has today's date.

If any of these fails, the status is `not_confirmed` (or `conflict` if two sources disagree), and `needs` says exactly what to check.

## 3. Event record format

One JSON file per issue. Keys:

```json
{
  "issue_id": "2026-11",
  "month_label": "November 2026",
  "prepared": "2026-11-04",
  "release_date": "not stated",
  "groups": ["Close to home", "Worth the drive"],
  "events": [
    {
      "group": "Close to home",
      "title": "Event name as the organizer writes it",
      "start": "2026-11-07",
      "end": "2026-11-07",
      "date_text": "Saturday, November 7",
      "time": "9:00 AM to 3:00 PM",
      "place": "Venue name, street address",
      "town": "Tubac",
      "cost": "Cost not stated",
      "who": "Open to the public",
      "summary": "One plain sentence about what happens.",
      "url": "https://organizer.example/event-page",
      "lead_url": "Where it was first found, not for print",
      "status": "confirmed | not_confirmed | conflict",
      "checked_on": "2026-11-04",
      "checked_at": "https://organizer.example/event-page",
      "needs": "What still has to be checked"
    }
  ],
  "open_items": ["Things that block the page and need Martha or access"]
}
```

`url` is the link that may be printed. It is empty until an organizer page is found. `lead_url` is never printed.

`release_date` must begin with YYYY-MM-DD. Any event whose `end` (or `start`, if there is no `end`) falls on or before that date is listed under "Left out" in the print-up instead of getting a review block. An event that starts before the release date and runs past it stays in, with a note.

Put the date as the source states it in `date_text` (including the weekday) and the date you believe it is in `start`. If they disagree, the weekday check flags it. That check caught a Green Valley Recreation listing that said "Friday, November 14" for 2026, a date that was a Friday in 2025.

## 4. Rules for the page copy

Write the page only from `confirmed` events that Martha marked Use.

- **Voice:** plain, warm, short. Soft hedges ("can", "may") where it fits. No em-dashes. None of the banned phrases in `07-Voice-Rules.md`. Martha's closing line "You're an MVP with me." belongs to letters and articles. Put it on this page only if she wants it.
- **Facts only.** Say what happens, when, where, what it costs and who may come. Do not write "perfect for seniors" or "great for families", "safe", or anything that tells readers who belongs. This is the Fair Housing rule in `12-Compliance.md`. The magazine serves 55+ communities, which is lawful, but event copy stays neutral.
- **No endorsements.** Add one line at the foot of the page: "Dates and details can change. Please check with the organizer before you go. Events are listed for information only." Martha may reword it.
- **No images from the organizer.** Event flyers, logos and photos are other people's branded material and are not approved images (`.claude/rules/image-sourcing.md`).
- **No market numbers** on this page. If one is ever added, it follows the numbers rule.
- **Size:** 8 to 10 events fit a page at reading size. If more are confirmed, prefer events close to Quail Creek and Green Valley and cut the drive-away ones first.
- **Order:** by date, grouped as in the file.

Layout of one entry:

```
Saturday, November 7, 9:00 AM to 3:00 PM
<Event name>
<Place>, <town>. <One plain sentence>. <Cost>. <Who may come>.
More: <short link text>
```

## 5. Links: digital and print

`issue.json` sets the channel policy: digital QR forbidden, digital call-to-action links required, print QR allowed once tested.

- **Flipbook and PDF:** a real clickable link on every event. Use the organizer's address. No QR codes in the digital copy. No shortened links.
- **Print:** write the address in short readable form. A QR code is allowed only after it has been scanned from a printed proof and landed on the right page.
- Run `scripts/check_links.py` again on the day the issue is rendered. A page that was fine two weeks earlier may be gone.
