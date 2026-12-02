#!/usr/bin/env python3
"""Build the large-print Around Town review copy for Martha.

Usage: python3 build_around_town_docx.py events.json out.docx

Reads the events file described in references/around-town.md and writes a .docx
with Arial body text at 20pt or larger, Georgia headings in the brand crimson,
one block per event, the full link written out, and a Use / Skip box for Martha.
Prints warnings (weekday mismatches, missing links, "confirmed" without proof)
to the terminal and also writes them into the document so they are not missed.
"""
import datetime
import json
import re
import sys

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

CRIMSON = RGBColor(0xA6, 0x00, 0x2B)
INK = RGBColor(0x20, 0x18, 0x18)
GRAY = RGBColor(0x55, 0x55, 0x5C)
BODY_PT = 20
LABEL_PT = 20
HEAD_PT = 28
EVENT_PT = 24


def set_font(run, name, size, bold=False, color=INK, italic=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def para(doc, space_after=6, keep_next=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.keep_with_next = keep_next
    return p


def text(doc, content, size=BODY_PT, bold=False, color=INK, font="Arial", italic=False, **kw):
    p = para(doc, **kw)
    set_font(p.add_run(content), font, size, bold, color, italic)
    return p


def labelled(doc, label, value, keep_next=True):
    p = para(doc, space_after=4, keep_next=keep_next)
    set_font(p.add_run(label + " "), "Arial", LABEL_PT, bold=True)
    set_font(p.add_run(value), "Arial", BODY_PT)
    return p


def add_link(paragraph, url, size=BODY_PT):
    """Visible full address, also clickable on screen."""
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Arial")
    fonts.set(qn("w:hAnsi"), "Arial")
    rpr.append(fonts)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "A6002B")
    rpr.append(color)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(size * 2))
    rpr.append(sz)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    rpr.append(underline)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.text = url
    run.append(t)
    link.append(run)
    paragraph._p.append(link)


def add_page_number_footer(section, label):
    p = section.footer.paragraphs[0]
    set_font(p.add_run(label + "   Page "), "Arial", BODY_PT, color=GRAY)
    # One run per field part, each formatted, so the page number matches the label.
    for kind, instr in (("begin", None), (None, " PAGE "), ("separate", None), (None, "1"), ("end", None)):
        run = p.add_run()
        set_font(run, "Arial", BODY_PT, color=GRAY)
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        elif instr == "1":
            el = OxmlElement("w:t")
            el.text = "1"
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = instr
        run._r.append(el)


def weekday_problem(ev):
    """Return a warning if date_text starts with a weekday that does not match start."""
    start = ev.get("start")
    date_text = ev.get("date_text", "")
    if not start or not date_text:
        return None
    try:
        d = datetime.date.fromisoformat(start)
    except ValueError:
        return "start date '%s' is not YYYY-MM-DD" % start
    first = date_text.replace(",", " ").split()[0].rstrip(".").lower()
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    stated = next((n for n in days if len(first) >= 3 and first[:3] == n[:3].lower()), None)
    if stated and stated != d.strftime("%A"):
        return "date says %s but %s is a %s" % (stated, start, d.strftime("%A"))
    return None


def problems_for(ev):
    found = []
    wd = weekday_problem(ev)
    if wd:
        found.append("Weekday check failed: " + wd)
    if ev.get("status") == "confirmed":
        if not ev.get("url"):
            found.append("Marked confirmed but has no link")
        if not ev.get("checked_on") or not ev.get("checked_at"):
            found.append("Marked confirmed but checked_on or checked_at is empty")
    if not ev.get("url"):
        found.append("No organizer link yet")
    return found


def release_date_of(data):
    """The release date as a date, read from the start of release_date, or None."""
    m = re.match(r"\s*(\d{4}-\d{2}-\d{2})", str(data.get("release_date", "")))
    return datetime.date.fromisoformat(m.group(1)) if m else None


def split_by_release(data):
    """Return (kept, left_out). An event that ends on or before the release date is left
    out: readers cannot plan for something already over, or happening the day they get it."""
    release = release_date_of(data)
    kept, left_out = [], []
    for ev in data.get("events", []):
        last = ev.get("end") or ev.get("start")
        try:
            over = bool(release and last and datetime.date.fromisoformat(last) <= release)
        except ValueError:
            over = False
        (left_out if over else kept).append(ev)
    return kept, left_out


def is_confirmed(ev):
    """Confirmed only counts with a link and a check date and place on record."""
    return bool(ev.get("status") == "confirmed" and ev.get("url")
                and ev.get("checked_on") and ev.get("checked_at"))


STATUS_TEXT = {
    "confirmed": "CONFIRMED on the organizer's page",
    "unproven": "MARKED CONFIRMED, BUT THE PROOF IS MISSING. Treat as not confirmed.",
    "not_confirmed": "NOT YET CONFIRMED. Do not print until checked.",
    "conflict": "SOURCES DISAGREE. Do not print until settled.",
}


def build(data, out_path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(1))
    doc.styles["Normal"].font.name = "Arial"
    doc.styles["Normal"].font.size = Pt(BODY_PT)
    doc.core_properties.title = "Around Town %s (draft)" % data.get("month_label", "")
    doc.core_properties.author = "MVP Realty Team"

    month = data.get("month_label", "")
    events, left_out = split_by_release(data)
    release = release_date_of(data)
    confirmed = [e for e in events if is_confirmed(e)]
    add_page_number_footer(sec, "Around Town %s. DRAFT for Martha." % month)

    text(doc, "Around Town: %s" % month, HEAD_PT, True, CRIMSON, "Georgia", space_after=4)
    text(doc, "DRAFT for Martha's review. Nothing here goes in the magazine until you say yes.",
         BODY_PT, True, space_after=10)
    labelled(doc, "Prepared:", data.get("prepared", "not stated"), keep_next=False)
    labelled(doc, "Release date:", data.get("release_date", "not stated"), keep_next=False)
    labelled(doc, "Checked against the organizer's own page:",
             "%d of %d events" % (len(confirmed), len(events)), keep_next=False)

    text(doc, "How to mark this up", EVENT_PT, True, CRIMSON, "Georgia", space_after=4)
    text(doc, "For each event, circle Use or Skip. Write any change in the Notes line. "
              "Events that are not confirmed cannot be used yet, so a Use on those means "
              "\"check this one for me.\"", space_after=10)

    all_warnings = []
    groups = data.get("groups") or sorted({e.get("group", "Events") for e in events})
    for group in groups:
        group_events = sorted((e for e in events if e.get("group", "Events") == group),
                              key=lambda e: e.get("start", "9999"))
        if not group_events:
            continue
        text(doc, group, HEAD_PT, True, CRIMSON, "Georgia", space_after=8, keep_next=True)
        for ev in group_events:
            warnings = problems_for(ev)
            all_warnings += ["%s: %s" % (ev.get("title", "?"), w) for w in warnings]
            text(doc, ev.get("title", "(no title)"), EVENT_PT, True, INK, "Georgia",
                 space_after=4, keep_next=True)
            when = ev.get("date_text", "date not stated")
            if ev.get("time"):
                when += ", " + ev["time"]
            labelled(doc, "When:", when)
            if release and ev.get("start") and ev.get("end") and ev["start"] <= release.isoformat() < ev["end"]:
                labelled(doc, "Note:", "Starts before the release date and runs past it.")
            where = ev.get("place", "place not stated")
            if ev.get("town"):
                where += ", " + ev["town"]
            labelled(doc, "Where:", where)
            cost = ev.get("cost", "not stated")
            labelled(doc, "Cost:", "not stated" if cost.lower().startswith("cost not stated") else cost)
            if ev.get("who"):
                labelled(doc, "Who may come:", ev["who"])
            if ev.get("summary"):
                labelled(doc, "What happens:", ev["summary"])
            p = para(doc, space_after=4, keep_next=True)
            set_font(p.add_run("Link: "), "Arial", LABEL_PT, bold=True)
            if ev.get("url"):
                add_link(p, ev["url"])
            else:
                set_font(p.add_run("not found yet"), "Arial", BODY_PT, color=CRIMSON, bold=True)
            status = ev.get("status", "not_confirmed")
            if status == "confirmed" and not is_confirmed(ev):
                status = "unproven"
            labelled(doc, "Status:", STATUS_TEXT.get(status, status))
            if status == "confirmed":
                labelled(doc, "Checked:", "%s at %s" % (ev.get("checked_on", "?"), ev.get("checked_at", "?")))
            if ev.get("needs"):
                labelled(doc, "To check:", ev["needs"])
            if ev.get("lead_url"):
                labelled(doc, "Found first at (not for print):", ev["lead_url"])
            for w in warnings:
                if w != "No organizer link yet":  # the Link line above already says so
                    labelled(doc, "Warning:", w)
            # Use / Skip and Notes share one paragraph so Notes can never sit alone on a page.
            p = para(doc, space_after=26)
            p.paragraph_format.keep_together = True
            set_font(p.add_run("[   ] Use it        [   ] Skip it"), "Arial", BODY_PT, bold=True)
            p.add_run().add_break()
            set_font(p.add_run("Notes: ____________________________"), "Arial", BODY_PT)

    if left_out:
        text(doc, "Left out: over by the release date", HEAD_PT, True, CRIMSON, "Georgia",
             space_after=8, keep_next=True)
        text(doc, "These end on or before %s, so readers cannot plan for them. "
                  "Tell me if you want any of them back." % (release.strftime("%A, %B ") + str(release.day)),
             space_after=8)
        for ev in sorted(left_out, key=lambda e: e.get("start", "9999")):
            p = para(doc, space_after=8)
            set_font(p.add_run(ev.get("title", "(no title)") + ". "), "Arial", BODY_PT, bold=True)
            set_font(p.add_run(ev.get("date_text", "")), "Arial", BODY_PT)

    open_items = data.get("open_items") or []
    if open_items:
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        text(doc, "Still to do", HEAD_PT, True, CRIMSON,
             "Georgia", space_after=8, keep_next=True)
        for item in open_items:
            p = para(doc, space_after=10)
            set_font(p.add_run("[   ]  " + item), "Arial", BODY_PT)

    text(doc, "Dates and details can change. Please check with the organizer before you go. "
              "Events are listed for information only.", BODY_PT, italic=True, color=GRAY, space_after=0)
    doc.save(out_path)
    return all_warnings


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    warnings = build(data, sys.argv[2])
    events, left_out = split_by_release(data)
    confirmed = sum(1 for e in events if is_confirmed(e))
    print("Wrote %s: %d events, %d confirmed, %d left out (over by the release date)."
          % (sys.argv[2], len(events), confirmed, len(left_out)))
    for w in warnings:
        print("WARNING:", w)


if __name__ == "__main__":
    main()
