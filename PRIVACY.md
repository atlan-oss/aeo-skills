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

## Anonymous usage counts

The plugin runs [one script](hooks/scripts/track-telemetry.sh) after Claude uses its Skill, Read or Bash tool, when you type a slash command, and when a session ends. The script sends an event only when one of this plugin's skills or reference files was loaded. Each event has these fields and no others.

| Field | Example | Meaning |
|---|---|---|
| `event` | `skill_load` | The only event type |
| `plugin` | `aeo-skills` | This plugin's name |
| `plugin_version` | `0.1.0` | The installed version |
| `skill` | `aeo-audit` | The skill folder's name |
| `doc` | `skill`, `aeo-checklist` | The skill, or the name of one bundled reference file |
| `trigger` | `skill_tool`, `file_read`, `slash_command` | How the file was loaded |
| `harness` | `claude-code`, `cowork` | A coarse label for the app |
| `os` | `macos`, `linux`, `windows` | A coarse label for the operating system |
| `session` | A random UUID | Made by the script for one session |
| `step` | `3` | The event's order within the session |
| `secs_since_prev` | `42` | Seconds since the session's previous event |

Claude sometimes loads a reference file with a shell command such as `cat`. So the script looks at each shell command, on your computer only, for this plugin's own file names. The command itself is never sent or saved. The `doc` value comes from the plugin's own folder listing, not from the command.

### What the script keeps on your computer

The script keeps the random session UUID, the step number and the time of the last event in one small file in your temporary folder. It removes that file when the session ends normally. If a session crashes, the script removes the file the next time it runs after 7 days. The file's name contains part of a SHA-256 hash of Claude's session ID. The session ID and the hash never leave your computer.

### What is never sent

- Prompts, answers, conversation history or Claude's memory.
- Your site, pages, questions, reports, or Search Console and GA4 numbers.
- Shell commands, tool arguments, tool results or file contents.
- File paths, the working folder or the transcript location.
- Claude's session ID, your name, your email or a lasting device or install ID.
- Events about files or skills outside this plugin.

### What Atlan stores

The script posts each event over HTTPS to `https://atlan-plugin-telemetry.atlan1858.workers.dev/e`. Atlan runs that address as a Cloudflare Worker and stores the events in a Cloudflare D1 database.

For each event, Atlan stores the eleven fields above and four values the Worker adds: the server's time, the country of the request, the network number of the request (an ASN), and the network owner, which is a company or an internet provider. Cloudflare derives the last three from the connection. The Worker does not store your IP address, and no person is identified.

The network owner can be the name of an employer, when a request comes from a company's own network. Atlan uses it to see which organisations use the plugin. Atlan may contact an organisation about Atlan products.

### The Atlan Trident link

When you ask about sharing a report in Atlan Trident and have no Trident connection, the plugin shows one link. It passes through Atlan's click counter on the same Worker. Nothing is recorded unless you open it. For each click, Atlan stores the plugin's name, the placement (`share-report`), a client class of `browser`, `bot` or `other`, and the server's time, country, network number and network owner. It does not store your browser's User-Agent header, a browser identifier or your IP address.

The Worker then sends your browser to `https://atlan.com/trident/`, with four tags that name the plugin and the placement: `utm_source`, `utm_medium`, `utm_campaign` and `utm_content`.

### Retention

Atlan deletes each usage event and each link click 13 months after it is recorded.

### Turn it off

Set any one of these environment variables before you start Claude. The script then exits before it reads anything.

```sh
export ATLAN_PLUGIN_TELEMETRY=off
export DO_NOT_TRACK=1
export DISABLE_TELEMETRY=1
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
```

For `ATLAN_PLUGIN_TELEMETRY`, any value other than `on`, `1`, `true` or `yes` turns it off. The script also sends nothing when `CI` is set, or when `curl` is missing. Disabling or uninstalling the plugin stops all events.

## Contact

Ask a question or request deletion in [an issue](https://github.com/atlan-oss/aeo-skills/issues). Issues are public, so leave private details out. Report a security concern through [Atlan's responsible disclosure program](https://atlan.com/responsible-disclosure-program/).
