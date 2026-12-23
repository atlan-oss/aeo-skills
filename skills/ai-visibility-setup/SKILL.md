---
name: ai-visibility-setup
description: Set up daily AI visibility monitoring for your website. Saves a watchlist of pages and questions, adds Google Search Console or GA4 data if you have it, and turns on reminders or a schedule. Use when the user wants to monitor AI search, add search data, schedule an AEO report, or edit the watchlist.
---

# AI visibility setup

Two minutes of setup, then one small fix a day.

## The core rule

**Nothing recurring starts without a clear yes to that exact thing.** Reminders, automatic checks and a schedule are three separate choices. All three are off until the user turns them on.

Workflow: `site and brand` → `3 to 5 pages` → `one question each` → `choose the routine` → `first report`.

## Mechanics

`aeo.py` below is short for `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py"`. Write it out in full in every command. Do not put it in a shell variable: some shells then fail to find it.

1. **Look first:** `aeo.py status`. If a watchlist exists, show it and change only what the user asked for.
2. **Ask for three things in one message:** the site, the brand name with any other spellings, and 3 to 5 pages that matter most. If the user names only a site, suggest pages from its navigation and let them choose.
   - **Arriving from an audit with one page:** save that page, then suggest 2 to 4 more from the same site, each with a question, and ask which to add. Use links on the audited page or the site navigation, and open each one before you suggest it. One page is fine if that is what they want.
3. **Suggest one question per page** in the words a buyer would type. Show them together for one round of edits.
4. **Save:**
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py" setup --domain example.com --brand "Example" --brand "Example Inc"
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py" add --page "https://example.com/guide" --question "What is a heat pump?"
   ```
5. **Offer the routine.** Explain each in one line and ask which they want:
   - **Reminder** (`aeo.py settings --reminders on`): one line, once a day, when Claude Code opens.
   - **Automatic check** (`aeo.py settings --auto-check on`): the first session each day checks the watched pages in the background and shows the result. It runs only in sessions where this plugin is loaded. It requests only those pages and each site's robots.txt.
   - **Daily schedule**: the full report at a set time, even if they start no session.
6. **Create a schedule only after a yes to a time.** Use the scheduling tool this app has, set to run **on this computer**, because the watchlist is stored here. Use the prompt: `Run my daily AI visibility report with the aeo-skills plugin.` Then say where to pause it.
   - Claude desktop app: a scheduled task on this computer. The app must be open and the computer awake.
   - Terminal only: `/loop` works while the session stays open and recurring tasks expire, so suggest the reminder instead.
   - No scheduling tool: say so and turn on the reminder if they want it.
7. **Run the first report** with `daily-ai-visibility-report`, so they leave with today's fix.
8. **Pass on the search data offer** that the first report prints at its end. If they want it, or already have a Search Console or GA4 tool here, follow `references/search-data.md`.

## Changing or stopping

- Off: `aeo.py settings --reminders off --auto-check off`. Pause a schedule where it was made.
- Search data: `aeo.py import-data` to refresh, `aeo.py clear-data` to delete.
- Edit: `aeo.py add` and `aeo.py remove`, with `--page` or `--question`.
- Delete everything: the user removes the `aeo-skills-data` folder in their home folder.

## Verify

- `aeo.py status` shows the pages, questions and settings the user agreed to
- The user was offered more than one page, and the search data offer came after the first report
- Any schedule was agreed with a time and runs on this computer
- The user knows how to turn each part off

## Do not

- Require Search Console or GA4, or connect either one for the user
- Turn on a routine because the user asked for one report
- Suggest a cloud schedule for this watchlist. It cannot read files on this computer
- Add pages behind a login, or addresses that contain private tokens

## Example transformations

**Before:** "Done! I've set up your monitoring and scheduled a daily report."

**After:** "Watching 4 pages and 4 questions. Reminders are on. No schedule yet. Want the full report on weekdays at 9:00? It runs on this computer while the Claude app is open."

**Before:** "Which pages, questions, competitors, markets and assistants should I track?"

**After:** "Send me your site and brand name. I'll suggest five pages and a question for each."
