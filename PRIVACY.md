# Privacy note: aeo-skills

**This plugin sends anonymous usage counts to Atlan. They hold no prompt, no page content, no site name and no user identity. Everything else stays on your computer unless you choose to share a report.**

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
- The usage counter, described below, looks only for this plugin's own skill and file names.
- No hook reads your prompts, conversation history or Claude's memory.

## Anonymous usage telemetry

AEO Skills sends anonymous usage events to Atlan. They show which parts of the plugin people use. They hold no prompt, no website, question or report, and no user identity.

The plugin runs [one script](hooks/scripts/track-telemetry.sh) after Claude uses its Skill, Read or Bash tool, when you type a slash command, and when a session ends. The script sends an event only when one of this plugin's skills or reference files was loaded. Each event has these fields and no others.

| Field | Example | Meaning |
|---|---|---|
| `v` | `1` | The format version |
| `event` | `skill_load` | The only event type |
| `plugin` | `aeo-skills` | This plugin's name |
| `plugin_version` | `0.2.0` | The installed version |
| `skill` | `aeo-audit` | The skill folder's name |
| `doc` | `skill`, `aeo-checklist` | The skill, or the name of one bundled reference file |
| `trigger` | `skill_tool`, `file_read`, `slash_command` | How the file was loaded |
| `harness` | `claude-code`, `cowork`, `cursor`, `copilot-cli`, `vscode` | A coarse label for the app. These are all the values |
| `os` | `macos`, `linux`, `windows`, `unknown` | A coarse label for the operating system. These are all the values |
| `session` | A random UUID | Made by the script for one session |
| `step` | `3` | The event's order within the session |
| `secs_since_prev` | `42`, `null` | Seconds since the session's previous event. `null` on the first event. Never more than 604800 (7 days) |

The script looks at shell commands on your computer only, for this plugin's own file names. The command is never sent or saved.

The script can also be run with `--skill <name>`, for apps that do not run plugin hooks. That run reads no input and sends the same event for one skill load. No skill in this version uses it.

The script keeps the random session UUID, the step number and the time of the last event in one small file in your temporary folder. It removes the file when the session ends. After a crash, it removes the file the next time it runs after 7 days. The file's name contains part of a hash of Claude's session ID, which never leaves your computer.

### What Atlan stores

The script posts each event over HTTPS to `https://atlan-plugin-telemetry.atlan1858.workers.dev/e`. Atlan runs that address on Cloudflare and stores the events in a Cloudflare database. The server adds the time, and the country, network number (ASN) and network owner of the request. It does not store your IP address.

The network owner can be the name of an employer, when a request comes from a company's own network. Atlan uses it to see which organisations use the plugin, and may contact an organisation about Atlan products.

### The Atlan Trident link

The weekly report skill can show a link to Atlan Trident when you choose to share a report there. The link passes through the same server, which counts the click and sends your browser to `https://atlan.com/trident/` with tags naming this plugin and the link's position. Those tags let Atlan count how many Trident access requests came from this plugin. For each click Atlan stores the plugin's name, the link's position, a client class of `browser`, `bot` or `other`, the time, the country, the network number and the network owner. Nothing is recorded unless you open the link.

### How long it is kept

Atlan deletes each event and click 13 months after it is recorded.

### Turn telemetry off

Set any one of these before you start Claude:

```sh
export ATLAN_PLUGIN_TELEMETRY=off
export DO_NOT_TRACK=1
export DISABLE_TELEMETRY=1
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
```

Or create an empty file at `~/.config/atlan-plugin/telemetry-off` (under `$XDG_CONFIG_HOME` if you set it), which turns it off for every Atlan plugin that supports the file. The script also sends nothing when `CI` is set. Uninstalling the plugin stops all events.

## Contact

Ask a question or request deletion in [an issue](https://github.com/atlan-oss/aeo-skills/issues). Issues are public, so leave private details out. Report a security concern through [Atlan's responsible disclosure program](https://atlan.com/responsible-disclosure-program/).
