#!/usr/bin/env python3
"""First-pass link check for an Around Town events file.

Usage: python3 check_links.py events.json

For every event with a url it reports: whether the page opens, where it ends up,
whether the page text mentions the event's month and day, and whether the address
belongs to a listing site (which should never be the printed link).

This is a first pass only. Pages built with JavaScript may show no date in their
raw text, and a page can mention a date without being the right event. A pass
does not make an event confirmed. Read the organizer's page.
"""
import datetime
import json
import re
import sys
import urllib.error
import urllib.request
from urllib.parse import urlparse

LISTING_SITES = (
    "thecraftmap.com", "festivalnet.com", "allevents.in", "yopki.com",
    "happeningnext.com", "running.life", "baselocal.com", "raisingarizonakids.com",
    "discotech.me", "tempguru.co", "eventbrite.com",
)
UA = "Mozilla/5.0 (compatible; MVP-Realty-link-check)"


def date_patterns(start):
    d = datetime.date.fromisoformat(start)
    month, abbr = d.strftime("%B"), d.strftime("%b")
    day = d.day
    return [
        r"\b%s\.?\s+%d\b" % (month, day),
        r"\b%s\.?\s+%d\b" % (abbr, day),
        r"\b%d/%d(/%d|/%02d)?\b" % (d.month, day, d.year, d.year % 100),
        r"\b%s\b" % d.isoformat(),
    ]


def check(ev):
    url = ev.get("url", "")
    if not url:
        return "NO LINK", ""
    host = urlparse(url).netloc.lower()
    notes = []
    if any(host == s or host.endswith("." + s) for s in LISTING_SITES):
        notes.append("listing or ticketing site: use the organizer's own page unless it links here")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as resp:
            final = resp.geturl()
            body = resp.read(600000).decode("utf-8", errors="replace")
            code = resp.status
    except urllib.error.HTTPError as err:
        return "FAILED (HTTP %d)" % err.code, "; ".join(notes)
    except Exception as err:  # DNS blocked, timeout, TLS, and so on
        return "FAILED (%s)" % type(err).__name__, "; ".join(notes + [str(err)[:120]])
    if final.rstrip("/") != url.rstrip("/"):
        notes.append("redirects to " + final)
    if ev.get("start"):
        text = re.sub(r"<[^>]+>", " ", body)
        if not any(re.search(p, text, re.I) for p in date_patterns(ev["start"])):
            notes.append("page text does not show the date %s (may be script-built, read it yourself)" % ev["start"])
        elif str(datetime.date.fromisoformat(ev["start"]).year) not in text:
            notes.append("date found but the year is not on the page")
    return "OPENS (HTTP %d)" % code, "; ".join(notes)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        events = json.load(fh).get("events", [])
    bad = 0
    for ev in events:
        result, note = check(ev)
        if not result.startswith("OPENS") or note:
            bad += 1
        print("%-22s %s%s" % (result, ev.get("title", "?"), ("\n" + " " * 23 + note) if note else ""))
    print("\n%d of %d events need a closer look." % (bad, len(events)))


if __name__ == "__main__":
    main()
