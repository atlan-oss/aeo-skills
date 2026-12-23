---
name: get-cited-by-ai-search
description: Rewrite a page or intro so ChatGPT, Perplexity, Claude, Gemini and Google AI Overviews can quote and cite it. Writes an answer-first opening, title, meta description, table and FAQ, with no invented facts. Use when the user wants to show up in AI answers, get cited by ChatGPT, rank in AI search, rewrite content for AEO or GEO, or optimize for AI Overviews.
---

# Get cited by AI search

Rewrite the parts of a page an AI assistant is most likely to quote, without adding a single fact the user did not supply.

## The core rule

**Answer completely in the first two or three sentences, then prove it.** The opening does the most work, so spend most of the effort there. A rewrite may move, cut and sharpen. It may not invent.

Workflow: `find the question` → `see what gets cited now` → `new page or refresh?` → `rewrite the opening` → `fix the sections` → `run Verify`.

## Mechanics

1. **Name the one question** the page answers, in a reader's words. No page yet? Ask for the site and the question they want to be the answer to.
2. **Check the page can be reached.** For a live URL run `aeo-audit` first. If a search bot is blocked, say so before you write anything.
3. **Look at what is cited now.** If you have web search, search the question word for word and open the top sources. Note the words they share and what none of them offers. Say this shows search results, not what every assistant cites.
4. **Decide: refresh or new page.** Refresh if the page already answers this question. Suggest a new page if its title and H1 answer a different one. If another page on the site already answers it, improve that one.
5. **Rewrite the opening** with the pattern for the page type in `references/page-patterns.md`: the answer, what completes it, a named thing with a link, then the user's own evidence tied to their name.
6. **Rewrite the title, H1 and meta description** in the question's words. Meta description: 70 to 160 characters that answer it.
7. **Fix the sections.** H2s become the reader's next questions. Each section opens with its answer and names its subject. Comparisons become a table.
8. **Mark every gap.** Write `[add source: ...]` or `[add your number: ...]`. List the gaps at the end.
9. **Show before and after** for each change with a one-line reason. Edit a file only when asked.
10. **After it is published**, log the change so its effect can be checked later:
    ```bash
    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py" log-fix --page "<url>" --check rewrite --note "<what changed>"
    ```

## Verify

- Read the first three sentences alone. They answer the question
- Every fact, number, name and quote was in the original or came from a linked source you opened
- No section opens with "This", "It" or "As mentioned above"
- The FAQ adds questions instead of repeating the body
- One page changed at a time, so the result can be read

## Do not

- Invent a statistic, customer, quote, author or date
- Change the updated date or the year in the title without a real content change
- Repeat the brand name in every section. Use it where the brand is the subject
- Rank the user's own product first unless the stated criterion puts it there
- Promise a citation

## Example transformations

**Before:** "In today's fast-changing world, homeowners want comfort. Our heat pumps make it effortless."

**After:** "A heat pump is a device that heats or cools a building by moving heat instead of making it. In winter it brings warmth in from the outside air or ground, and in summer it runs in reverse. [add source: an energy agency's guide]"

**Before:** H2 "Overview", opening "This is important because it reduces risk."

**After:** H2 "Do heat pumps work in cold weather?", opening "Heat pumps work in cold weather, but they deliver less heat as the outside air gets colder. [add source: your model's tested range]"
