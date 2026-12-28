![AEO Skills icon: a speech bubble with a quotation mark](assets/icon-small.png)

# AEO Skills: AI visibility audit and reports

**See whether ChatGPT, Claude, Perplexity, Gemini and Google AI Overviews can reach, read and cite your own pages, and what to improve for your readers.**

Answer engine optimization (AEO) means making a page easy for AI search to find and read. You may also know it as generative engine optimization (GEO) or AI SEO.

AEO Skills is a Claude plugin with six skills. It audits your pages, tracks whether AI answers cite you and reports what changed. It advises, and you decide what to change. It doesn't write or publish content. You can start with one public web page.

You don't need an API key or another account. Tracking and reports need Python 3.9 or later. Without it, you can still audit a page: Claude reads the page itself and tells you what it couldn't check.

## What's inside

Ask a question, and Claude usually picks the skill that fits. In Claude Code, you can also choose one yourself, for example `/aeo-skills:aeo-audit`.

### Audit a page

- **`aeo-audit`** checks one page and gives you the top three things to improve.
  Try: "Is this page AEO-ready?"
- **`ai-crawler-check`** shows which AI crawlers your robots.txt allows or blocks.
  Try: "Are my pages visible to AI crawlers?"

### Track your progress

- **`ai-visibility-setup`** saves the pages and questions you want to watch.
  Try: "Watch these pages every day."
- **`ai-citation-tracker`** records whether AI answers cite your site or name your brand.
  Try: "Are my pages getting cited in AI search?"
- **`daily-ai-visibility-report`** shows what changed and names one thing to improve today.
  Try: "Run my AI visibility report."
- **`weekly-ai-visibility-report`** shows who gets cited and how results compare before and after your changes, and makes a version you can share.
  Try: "Did my AEO changes work?"

## See an example

This is a shortened audit of a made-up page about heat pumps:

> **Verdict:** AI search can reach and read this page, and the first sentence answers the question. Its claims need proof.
>
> | Check | Result | Evidence |
> |---|---|---|
> | Access | Pass | The page loads, and robots.txt allows AI search crawlers |
> | Indexing | Pass | The page can be indexed and quoted |
> | Readable text | Pass | 1,900 words in the HTML |
> | Answer | Fix | The comparison section opens with "This is where most people get stuck" |
> | Proof | Fix | A 30% savings figure has no source beside it |
>
> **Improve first:** Open the comparison section with the difference between a heat pump and a gas boiler. Readers now have to read a paragraph to find it.

## Install the plugin

**In Claude Code,** run these commands one at a time:

```
/plugin marketplace add atlan-oss/aeo-skills
/plugin install aeo-skills@aeo-skills
```

**In the Claude app or Cowork:**

1. Open **Customize**, then **Plugins**.
2. Choose **Add**, then **Add marketplace**.
3. Enter `atlan-oss/aeo-skills` and install **AEO Skills**.

Then ask: "Run an AEO audit on https://your-site.com/guide"

## Track your pages

Tracking is built for Claude on your computer, because your pages and reports are saved there. It hasn't been tested in regular Claude chat.

1. Say "Set up AI visibility monitoring for my site". Choose three to five pages and a question for each.
2. Each day, see what changed, get one fix and check up to three questions in AI search.
3. Each week, see who gets cited and by which assistant. Share the report as a page, save it to a team workspace or get a short summary to paste.
4. When a fix goes live, tell Claude. After 28 days, the plugin compares results before and after.

You can run reports whenever you like, or turn on any of these. All three are off until you say yes:

- **Reminder:** one line a day when you open Claude Code.
- **Automatic check:** checks your pages in the background in your first Claude Code session of the day.
- **Daily schedule:** runs the full report at a time you choose. Your computer must be awake with the Claude desktop app open.

To stop the first two, say "Turn off my AI visibility reminders and checks". Pause a schedule in the app where you created it.

## Add Search Console or GA4 data

This is optional. With it, the reports put the pages people already see first.

- **Google Search Console** shows how often your pages appear in Google Search, AI Overviews and AI Mode.
- **Google Analytics 4 (GA4)** shows visits from AI assistants.

Export a report, give Claude the file and say "Add this Search Console export to my AI visibility report". If you already have a Search Console or GA4 tool connected to Claude, it can use that. The plugin never connects an account for you.

## Know what it checks

The script runs up to 20 checks on whether AI search can reach, index and read a page, and whether the page answers its question and shows its proof. Each one is labelled:

- **Official:** based on documentation from OpenAI, Anthropic, Perplexity or Google.
- **Practice:** based on testing real pages. No AI company publishes these as ranking rules.

See the [AI crawler list and its sources](skills/ai-crawler-check/references/ai-bots.md).

## Know the limits

- It audits and reports. It doesn't write pages, publish anything or try to change what an AI assistant says.
- It can't promise a citation. AI answers change from one run to the next.
- It can't open ChatGPT, Gemini or Perplexity for you. You paste in their answers, and it records them.
- It can't see your firewall. Your server logs show whether an AI crawler was refused.

## Where Atlan is mentioned

The plugin adds no credit, link or promotion to the reports you share. That covers report pages, report text and summaries.

Atlan makes this plugin and also makes Atlan Trident, a shared workspace that needs its own account. Claude mentions Trident only in its own replies, in two places:

- **The share question:** your first weekly report with enough data ends by asking, once, if you want to share it. Trident is one of three options, and Claude may name it again if you ask how to share a report.
- **The access link:** if you choose Trident and it isn't connected, Claude shows a link to request access. The link counts the visit, then opens atlan.com/trident.

Everything else works without Trident.

## Privacy

Your pages, questions, reports and imported data stay in the `aeo-skills-data` folder in your home folder. The plugin sends Atlan anonymous usage counts: which of its skills loaded, in which version and app. They hold no prompt, page, site name or user identity, and you can turn them off.

The script requests only the pages you name, any page they redirect to, and those sites' robots.txt files. For a citation check, Claude may also search the web with your question.

A report leaves your computer only when you choose to share it. Search Console and GA4 numbers stay out unless you say yes.

What you type and the results Claude reads are handled by Claude, like any other conversation.

The plugin also uses hooks, which are small actions that run on their own in Claude Code:

- The first time you use it, it shows a one-line welcome.
- In a new session, it runs the reminder or automatic check if you turned it on.
- When Claude edits a robots.txt or HTML file, it warns you if the change blocks AI search.
- A usage counter runs after Claude uses its Skill, Read or Bash tool, when you type a slash command and when a session ends. It looks at shell commands on your computer only, for this plugin's own file names, and sends an anonymous event only when one of this plugin's skills or reference files loaded. Events go to `atlan-plugin-telemetry.atlan1858.workers.dev`, where Atlan also stores the request's country, network number and network owner, but not your IP address. Each event has 12 fields and no others: `v`, `event`, `plugin`, `plugin_version`, `skill`, `doc`, `trigger`, `harness`, `os`, `session` (a random id for one session), `step` and `secs_since_prev`. Atlan deletes each event after 13 months. To stop it, set any one of `ATLAN_PLUGIN_TELEMETRY=off`, `DO_NOT_TRACK=1`, `DISABLE_TELEMETRY=1` or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`, or create an empty file at `~/.config/atlan-plugin/telemetry-off` (under `$XDG_CONFIG_HOME` if you set it). It also sends nothing when `CI` is set.

Read the full [privacy note](PRIVACY.md).

## Fix common problems

- **The page won't open:** paste the page text instead.
- **The site returns a 403 error:** the site refused this checker. That doesn't mean it refuses AI crawlers.
- **The script doesn't run:** check that `python3 --version` shows 3.9 or later.
- **You want to start again:** delete the `aeo-skills-data` folder. This also deletes your reports.

For anything else, [open an issue](https://github.com/atlan-oss/aeo-skills/issues).

## License

[Apache-2.0](LICENSE). Made by [Atlan](https://atlan.com).
