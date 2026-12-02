---
name: mashore-method-operator
description: Use when Martha asks to post, schedule, publish or edit content inside Mashore Method (website blogs and pages, social posts, videos) or to pull its analytics and recommend which videos to boost. Works in Martha's own signed-in browser, one approved item at a time. UNTESTED until the walkthrough in references/walkthrough-needed.md is filled in and one supervised dry run passes.
---

# Mashore Method Operator

**Status: DRAFT, UNTESTED (2026-11-05).** I have never seen the inside of Martha's Mashore Method account. The click-by-click steps below are blank on purpose. Do not guess them. Fill them from the walkthrough, then test with Martha watching.

## What this skill is for

Zane used to do this by hand (he no longer works for Martha, 2026-11-12): posting website blogs, social posts and videos in Mashore Method, and reading its analytics so Martha can decide which videos to boost. Martha's ChatGPT scripts, blogs, posts and thumbnails are approved by Martha, then handed off. This skill covers the "hand off and click" part.

## It only works when

1. The session runs on Martha's computer, in the Claude desktop app or with Claude in Chrome connected. A cloud session cannot reach her computer, and this skill does not work there. Say so and stop.
2. Martha is signed in to Mashore Method herself. She may be watching or not, but she is the one who signs in.
3. The site has been allowed in the browser tool's permissions. If it is refused, tell Martha and stop. Never work around a refusal.

Before the first step, read the browser skill that matches the tools present: `chrome-browser` for `mcp__claude-in-chrome__*` tools, `built-in-browser` for `Claude_Browser` tools. Start with the tab context, then work in a new tab.

## Hard rules (these never bend)

- **Approval gate.** Nothing is published, scheduled or turned on without Martha's explicit yes for that item in the current session. Scheduling counts as publishing. Save as draft first and show Martha what is saved.
- **One item at a time.** Finish and verify one post before opening the next.
- **Never type a password, login code or answer to a security question.** If a sign-in page, 2FA prompt or CAPTCHA appears, stop and ask Martha to complete it.
- **No settings, no admin.** Do not change account settings, billing, domains, users, integrations or workflows. Do not turn on any automation. Do not delete anything.
- **No spending.** Do not boost, promote or create an ad. Recommend only. Martha decides and pays. (Her rule: ask before spending money.)
- **Images.** Approved images only, per `.claude/rules/image-sourcing.md`. If an image is not clearly in `Agent-OS/07-Marketing/Brand-Assets/` or approved by Martha for this use, say "I do not know if this image is approved" and stop. Run the screening list in that file.
- **Numbers.** Market numbers only from Martha's dated MLS pull, with source and date. No closings counts, ratings or rates without proof. See `.claude/rules/numbers-and-partner-default.md`. If a number is not in the approved content, say "I do not know."
- **Spelling.** "Buyers," not "Buyer," in names, titles and labels. The 2-page document is the Buyers pamphlet. The book-length document is the Buyers Guide. See `.claude/rules/buyers-spelling-and-pamphlet.md`.
- **Website address.** `https://mvp-realtyteam.com`, never with www.
- **Voice.** Follow `Agent-OS/11-Brand-System/07-Voice-Rules.md`. Do not rewrite approved text. Paste it exactly. If it breaks a voice rule, tell Martha before posting.
- **Dialogs.** Do not click anything likely to raise a browser pop-up (for example Delete) without warning Martha first.

## Stop and ask Martha when

- A tool call or click fails twice, or a page element is not where the walkthrough says.
- Anything shows billing, payment, a plan upgrade, or a permission request.
- The page looks different from the walkthrough, or a field is missing.
- The approved text does not fit the field, or the image is the wrong size.
- You are about to do anything not listed in this skill.

Do not retry the same failing action. Say what you tried and what you saw.

## Daily flow (once the walkthrough is filled in)

1. **Intake.** Find today's approved items at: `[TO FILL: where Martha's approved content lands today]`. An item is approved only if Martha said so in writing for that item. Do not use anything marked draft.
2. **Check each item** against the hard rules (image, numbers, spelling, voice). Report problems before touching Mashore Method.
3. **Enter it as a draft** using the steps for that content type (below).
4. **Show Martha** what is saved, with a screenshot or the page text, and ask for her yes.
5. **Publish or schedule only after the yes.**
6. **Verify.** Load the live page or scheduled-post view and compare it to the approved text. Report any difference.
7. **Log it** in `Agent-OS/_Operations-Log.md` (short entry: what, where, when, any problems).

## Steps by content type

Every block is blank until filled from the walkthrough. Do not improvise.

- **Website blog post:** `[TO FILL]`
- **Website page edit:** `[TO FILL]` (Martha's earlier support thread about secure website editing suggests this one is tricky. Ask before attempting.)
- **Social post (which platforms, text, image, schedule time):** `[TO FILL]`
- **Video upload (title, description, thumbnail, category):** `[TO FILL]`. Video files live on Martha's computer. Ask Martha for the file; do not search her drives.

## Analytics and boost recommendations (read only)

1. Open the analytics view, `[TO FILL: where]`.
2. Copy the numbers exactly with the date range. If a number is not visible, write "I do not know."
3. Put them in a table: item, views, other measures Mashore Method shows, date range, date pulled.
4. Recommend which items might be worth boosting and why, with the numbers as evidence. Say where Martha may be wrong or what the numbers do not show. Martha decides. Do not touch any boost, ad or payment screen.

## Before this skill counts as built

1. `references/walkthrough-needed.md` is filled in for each content type.
2. Martha has asked Mashore Method support whether an API, connector or limited-access login exists. If one does, use that instead of clicking.
3. One supervised dry run: save a throwaway draft with Martha watching, verify it, delete the draft only with her yes, and log what went wrong.
4. Martha says "this works."
