# Search Console and GA4 data (optional)

Everything in this plugin works without this. The data adds two things: fixes on the pages people already see come first, and the weekly report shows search and AI traffic.

## What each kind adds

| Kind | Source | Columns the CSV needs | What it tells you |
|---|---|---|---|
| `ai-search` | Search Console, generative AI performance report, Pages tab | page, clicks, impressions | How often AI Overviews and AI Mode showed each page |
| `search` | Search Console, Performance report on Search results, Pages tab | page, clicks, impressions | Demand for each page in Google Search |
| `ai-visits` | GA4 report by landing page, with Session default channel group | landing page, channel, sessions | Visits from ChatGPT, Gemini, Copilot and other assistants |

If the user can give only one, ask for `ai-search`. With `ai-search` and `search` for the same dates, the weekly report also lists pages seen often in search but less in Google AI.

`aeo.py` below is short for the full `python3 ".../scripts/aeo.py"` command in the skill that sent you here. Write it out in full each time, and do not put it in a shell variable.

## Path 1: a file the user exports

1. Ask for the Search Console export. Give the zip to the script as it is: it finds the page table and the dates by itself. For any other CSV, also ask for the start and end dates.
2. Import it:
   ```bash
   aeo.py import-data --kind ai-search --file "<zip>"
   aeo.py import-data --kind search --file "<csv>" --start 2026-11-01 --end 2026-11-28
   ```
   A position column means it is the regular Performance report: use `search`.
3. For GA4, keep the channel column in the file. The script then counts only the AI Assistant channel. Pass `--only-ai` only when the user confirms the report was already filtered to it.

Pasted a table instead? Save it as a CSV file with the same column names, changing no values, then import it.

## Path 2: a connection the user already has

Use any read-only Search Console or GA4 tool in this conversation. It may come from a connector, an MCP server or a company gateway.

1. Ask which property, if more than one fits.
2. Request the last 28 full days, grouped by page. Search Console data can lag a few days, so end on the last day that has data.
   - `ai-search`: the Search Console API uses `type: web` with `scope: generativeAi`, from 18 May 2026 onward. If the tool has no such setting, use path 1 for this kind.
   - `search`: `type: web`, dimension `page`.
   - `ai-visits`: landing page and Session default channel group, metric sessions.
3. Write the rows to a temporary CSV file, exactly as returned. Import it with the dates you requested, then delete the file.
4. Refresh when the saved end date is more than 7 days old, and only while a tool is available.

The automatic check runs without Claude, so it cannot reach a connection. It uses the last imported numbers.

## No file and no connection

Say the reports work without it, and stop there. If the user asks how to connect, tell them to look for Search Console or Google Analytics in their Claude app's connector list, or to ask whoever manages their company's connectors. Never add, install or sign in to anything for them.

## Reading the numbers

- **Do not add `search` and `ai-search`.** Google includes AI features in web search totals.
- **0 can mean very small.** Search Console exports hidden small values as 0.
- **"Not in file" is not 0.** Search Console tables stop at 1,000 rows. In exports tested for this plugin, the pages with the most clicks were kept, so a page with many impressions and no clicks can be missing. Filter the report to that page to check it.
- **Totals cover the pages in the file,** not always the whole site.
- **`ai-visits` is a minimum.** Visits with no source count as Direct, and Google puts AI Overviews and AI Mode under Organic Search.
- **Impressions show reach, not citations in ChatGPT or Claude.** Use `ai-citation-tracker` for those.
- Data more than 35 days old stops deciding the order.

## Delete it

`aeo.py clear-data` removes the imported numbers and nothing else.

## Sources

- [Search Console: generative AI performance report](https://support.google.com/webmasters/answer/16984139)
- [Search Console API: search analytics query](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)
- [Search Console: what counts as a click and an impression](https://support.google.com/webmasters/answer/7042828)
- [GA4: default channel group, including AI Assistant](https://support.google.com/analytics/answer/9756891)
- [GA4: direct traffic](https://support.google.com/analytics/answer/15258820)
