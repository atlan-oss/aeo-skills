# Privacy note: aeo-skills

**This version sends no usage data to Atlan or anyone else.**

## What stays on your computer

The folder `aeo-skills-data` in your home folder holds:

- your site, brand names, watched pages and questions
- results of page checks, including short pieces of public page text such as titles and openings
- for each AI answer you log: the date, question, assistant, whether you were cited or named, and the domains it cited. The full answer is not kept
- if you choose to add them: page addresses with their Search Console or GA4 counts, and the dates they cover. `clear-data` deletes these
- your reports and settings

Delete the folder to delete all of it. Uninstalling the plugin does not remove it.

The plugin's own data folder, managed by Claude Code, holds one small file that records that the welcome line was shown.

## What goes over the network

- The script requests the web pages you name, any page they redirect to, and those sites' `robots.txt`. It identifies itself as `aeo-skills`. Those sites see a normal web request, including your IP address.
- When you ask for a citation check, Claude may search the web with your question, using the search tool in your Claude app.
- If you ask it to use a Search Console or GA4 tool you already connected, Claude requests page-level counts through that tool. The plugin has no connection of its own and never signs in for you.

## If you share a report

A report leaves your computer only after you pick where it goes. It names your site, watched pages and the domains AI answers cited. Search Console and GA4 numbers are left out unless you say yes.

- **As a page:** Claude creates it in your Claude account, private until you share it.
- **In Atlan Trident:** Claude saves the text in the workspace you choose, through a connection you already have. Atlan makes both Trident and this plugin. Trident's own terms and privacy policy apply there.
- **As a summary:** you get text to paste.

What you type, and the script's results, are handled by Claude like the rest of your conversation, under your agreement with Anthropic.

## What the hooks read

- When Claude edits a file, a hook looks at the file name. It opens only `robots.txt` and HTML files, checks them on your computer, and sends nothing.
- No hook reads your prompts, conversation history or Claude's memory.

## Anonymous usage counts: inactive

The file `hooks/scripts/track-telemetry.sh` could send four fields when a skill loads: `event`, `plugin`, `version` and `skill`. It has no working address in this version, so it sends nothing. If a later version turns it on, this note will first say who runs it, where the data goes and how long it is kept.

To switch it off in advance, set `AEO_SKILLS_TELEMETRY` to `off`, or `DO_NOT_TRACK` or `DISABLE_TELEMETRY` to `1`, in your shell settings.

## Contact

[Open an issue](https://github.com/atlan-oss/aeo-skills/issues). Issues are public, so leave private details out.
