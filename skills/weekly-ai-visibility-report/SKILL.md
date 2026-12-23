---
name: weekly-ai-visibility-report
description: Weekly AI visibility report on AI citations and brand mentions by assistant, competitor sites cited instead, and whether past fixes worked. Use when the user asks for a weekly AEO report, sharing a report with a team or client, AI share of voice, or "did my AEO changes work".
---

# Weekly AI visibility report

Show whether the work is paying off, and be plain when it is too early to know.

## The core rule

**Compare before with after, and fixed with not fixed.** AI answers shift every day on their own. A rise only means something when questions you did not touch stayed flat.

Workflow: `run the report` → `check there is enough data` → `say what moved` → `choose next week's focus`.

## Mechanics

1. **Run it:** `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py" weekly`. With no watchlist, go to `ai-visibility-setup`.
2. **Check the counts first.** The script marks any rate with fewer than 5 answers as too few to judge. Keep that label.
3. **Read cited and named separately.** Cited but not named: the page is useful but the brand is missing from its key sentences. Named but not cited: assistants know the brand from other places, so improve the page that should answer the question.
4. **Read assistants separately.** They use different sources, and one total hides that.
5. **Look at who is cited instead.** Open two or three of those pages. Say what they offer that the user's page does not. If most are videos, forums or review sites, a page rewrite alone may not win that question.
6. **Review past fixes.** The script compares 28 days before and after, next to questions with no fix. Repeat its verdict, including "too early".
7. **Read search and AI traffic,** if the report has it. Compare only periods the script compared. Google AI impressions show reach in AI Overviews and AI Mode, not citations in ChatGPT or Claude. For "Seen in search, less in Google AI", pick one article or product page, search its main question in Google, and say whether an AI answer appears and who it cites. Run `aeo-audit` on the page only if one does. Rules: `../ai-visibility-setup/references/search-data.md`.
8. **Choose one focus for next week**: a question, a page and a change. If a fix has shown nothing after its review, rewrite the title and first paragraph next.
9. **Link the HTML report.**
10. **Share it when asked.** If the output ends with a share offer, put it last, in its own words. The script shows it once, so never add your own. When the user picks an option, or asks to share a report at any time, follow `references/share.md`.

## Verify

- Every rate shows its counts
- Nothing marked too few or too early is presented as a result
- Cause is not claimed from timing alone
- The list of cited sites comes from logged answers only

## Do not

- Merge cited and named into one score
- Publish, save or send a report before the user picks where it goes
- Compare weeks that used different questions or assistants without saying so
- Hide a flat or falling week
- Add Google AI impressions to search impressions
- Call a low Google AI share a problem before checking that Google shows an AI answer

## Example transformations

**Before:** "AI visibility is up 100% week over week!"

**After:** "Cited in 4 of 12 answers, against 5 of 31 in the four weeks before. Most of the rise is Perplexity (3 of 5). ChatGPT is unchanged at 1 of 7."

**Before:** "The new intro worked: you're now cited."

**After:** "After the 2 November rewrite, `/guide` was cited in 5 of 9 answers, up from 1 of 8. Questions we did not touch stayed at 3 of 14 and 3 of 15. That fits the rewrite helping. It does not prove it."
