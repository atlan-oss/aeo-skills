---
name: daily-ai-visibility-report
description: Daily AI visibility report. Rechecks watched pages for blocked AI crawlers, noindex tags and weak answers, says what changed, and names one thing to improve today. Use when the user asks for their daily AEO report, AI search report, today's fix, "what changed", or the AI visibility report.
---

# Daily AI visibility report

What changed, one fix, and up to three questions to ask. Five minutes.

## The core rule

**One fix a day, and changes before opinions.** A blocked bot or a stray noindex can undo months of writing, so breakages come first. A quiet day is a real result. Say so and stop.

Workflow: `run the report` → `lead with what changed` → `do today's fix` → `ask today's questions` → `log it`.

## Mechanics

`aeo.py` below is short for `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py"`. Write it out in full in every command. Do not put it in a shell variable: some shells then fail to find it.

1. **Refresh search data only if it is in use.** When `aeo.py status` shows `search_data` more than 7 days old and a read-only Search Console or GA4 tool is available here, follow `../ai-visibility-setup/references/search-data.md`. Otherwise skip this and do not ask.
2. **Run it:** `aeo.py daily`. If it says there is no watchlist, go to `ai-visibility-setup`. To show a report that already ran today: `aeo.py show`.
3. **Lead with the headline**, then anything newly broken. If a page could not be read, call it not checked. Do not call it broken.
4. **Explain today's fix.** Open the page, quote the line or tag with the problem, and say what to change and why. For a technical block, give the exact robots.txt lines or tag. For the text, describe the change and leave the writing to the user.
5. **Ask today's questions.** Use `ai-citation-tracker` for up to 3 questions the report lists. In a scheduled run, collect only Claude's answer and list the rest for the user.
6. **Log what is done.**
   - Published: `aeo.py log-fix --page "<url>" --check <check id>`. It comes back for review after 28 days.
   - Does not apply: `aeo.py skip --page "<url>" --check <check id>` hides it for 30 days.
7. **Weekly:** if 7 days have passed since the last weekly report, offer `weekly-ai-visibility-report`.
8. **Link the saved HTML report** so the user can open or share it.
9. **Pass on the offer** if the output ends with one. Put it last, in one or two sentences with the link, and mark it optional. The script shows it once, so never add your own. If the user gives a file, follow `../ai-visibility-setup/references/search-data.md`.

## Output

Under 150 words before the fix:

- **Headline:** one sentence
- **Changed:** new problems, then repairs, then edits
- **Today's fix:** the page, the evidence, what to change
- **Questions:** results so far, as counts

## Verify

- The headline matches the script's counts
- Exactly one fix is presented as today's
- The fix's basis (official or AEO practice) is stated
- `log-fix` ran only after the user said the change is live

## Do not

- Pad a quiet day with extra findings
- Write page content for the user, or publish, commit or edit a site
- Read "passed" as a ranking score
- Guess traffic for a page marked "not in file"
- Say a fix caused a citation. The weekly report compares before and after

## Example transformations

**Before:** "Here are 14 issues across your 5 pages, in priority order..."

**After:** "5 pages checked. 1 new problem since Tuesday: `/pricing` now has a noindex tag. If that was not planned, remove it today. Everything else is unchanged."

**Before:** "Nothing changed, but here are some ideas to improve your AEO..."

**After:** "No checks changed since Monday. Today's fix: `/guide` opens with 'When it comes to heating your home', so readers wait for the answer. Start with your definition of a heat pump, which is now in the third sentence."
