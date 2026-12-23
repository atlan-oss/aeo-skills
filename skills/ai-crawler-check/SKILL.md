---
name: ai-crawler-check
description: Check whether AI crawlers can see your pages. Tests robots.txt for OAI-SearchBot, GPTBot, ClaudeBot, Claude-SearchBot, PerplexityBot and Googlebot, and writes the exact lines to change. Use when the user asks "are my pages visible to AI crawlers or agents", if ChatGPT, Claude or Perplexity can crawl their site, how to allow or block AI bots, or about llms.txt.
---

# AI crawler check

Show which AI bots a site's robots.txt lets in, and what each choice changes.

## The core rule

**Search bots and training bots are separate decisions.** Blocking GPTBot keeps content out of OpenAI's training. Blocking OAI-SearchBot keeps the site out of ChatGPT search answers. Many sites want the first and get the second by accident.

Workflow: `run the check on a real page` → `explain each blocked bot` → `write the smallest change` → `run Verify`.

## Mechanics

1. **Check a page that matters**, not only the home page. Rules often differ by folder.
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py" bots "<url>"
   ```
   Without a shell, open `<site>/robots.txt` and apply the rules in `references/ai-bots.md`.
2. **Report search bots first**: OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot. A block here is the finding.
3. **Report training bots as a choice.** Say what the current setting does. Do not call it an error.
4. **Report user-request bots with care.** OpenAI and Perplexity say robots.txt may not apply when a person asks the assistant to open a page.
5. **Write the smallest change** as a robots.txt block the user can paste. The script prints the rules each blocked search bot follows now. Keep the ones for private folders.
6. **Say what this cannot see.** A firewall or CDN can block a bot that robots.txt allows. Server or CDN logs settle that.
7. **If the user asks about AI agents or "A2A",** run this same check, and say in one line that A2A (Agent2Agent) is a protocol AI agents use to talk to each other, not a crawler. This plugin does not test A2A.
8. **Set the timing.** OpenAI and Perplexity say a change can take about 24 hours to take effect.

## Verify

- Each bot's purpose matches `references/ai-bots.md`
- The tested path is named in the answer
- The new block keeps existing rules, including rules for private folders
- Firewall and CDN rules are listed as not checked

## Do not

- Edit robots.txt on a live site or in a repository without the user's yes
- Suggest `Allow: /` for every bot when the user wants to block training
- Claim llms.txt controls crawling. It is an optional reading aid, and Google says it does not use it
- Imitate a bot's name to test a firewall

## Example transformations

**Before:** "You're blocking AI bots. Remove the Disallow lines."

**After:** "robots.txt blocks GPTBot and OAI-SearchBot on `/blog/`. The first is a training choice you may want. The second keeps `/blog/` out of ChatGPT search answers. To change only that, add: `User-agent: OAI-SearchBot` then `Allow: /blog/`."

**Before:** "robots.txt looks fine, so ChatGPT can read your site."

**After:** "robots.txt allows all four search bots on `/pricing`. I cannot see your firewall. Search your CDN logs for OAI-SearchBot requests that got a 403."
