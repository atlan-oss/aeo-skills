<p align="center"><img src=".claude-plugin/icon.png" alt="AEO Skills icon: a speech bubble with a quotation mark" width="96"></p>

# AEO Skills: AI search optimization and citations

**Find out why ChatGPT, Claude, Perplexity, Gemini or Google AI Overviews may not cite your page, and get the fix written for you.**

Seven Claude skills for answer engine optimization (AEO), generative engine optimization (GEO) and AI SEO. Audit a page, check AI crawlers, rewrite the opening, track AI citations, and get a short AI visibility report every day. No API key, no account, nothing to install beyond the plugin.

## Try it first

Paste one of these. No setup needed.

- `Run an AEO audit on https://your-site.com/guide`
- `Is my robots.txt blocking ChatGPT search? https://your-site.com`
- `Rewrite this intro so it can get cited by AI search: [paste]`

### What you get back

A shortened example, for a made-up page about heat pumps:

> **Verdict:** AI search can reach, index and read this page, and it answers the question in its first sentence. What holds it back is proof.
>
> | Gate | Result | Evidence |
> |---|---|---|
> | Access | Pass | Page loads. robots.txt lets the AI search bots in |
> | Indexing | Pass | Indexable, snippets allowed |
> | Readable text | Pass | 1,900 words in the HTML |
> | Answer | Fix | The comparison section opens with "This is where most people get stuck" |
> | Proof | Fix | A savings figure of 30% has no source beside it |
>
> **Fix 1.** Name both things in the first sentence: "A heat pump moves heat into a home, while a gas boiler burns fuel to make it."

## Install

**Claude chat and Cowork:** search for `AEO Skills` in Claude's plugin directory.

**Claude Code:**

```
/plugin marketplace add atlan-oss/aeo-skills
/plugin install aeo-skills@aeo-skills
```

## What you can ask

| You ask | Skill | What it stops |
|---|---|---|
| "Is this page AEO-ready?" or "How do I fix AEO for my page?" | `aeo-audit` | Rewriting a page that a search bot cannot even open |
| "Are my pages visible to AI crawlers?" | `ai-crawler-check` | Leaving AI search by accident when you only meant to refuse training |
| "Rewrite this so AI Overviews can quote it" | `get-cited-by-ai-search` | Warm-up openings, and invented statistics |
| "Are my pages getting cited in AI search?" | `ai-citation-tracker` | Reading a trend into one answer |
| "Watch these pages every day" | `ai-visibility-setup` | Recurring jobs you never agreed to |
| "Run my AI visibility report" | `daily-ai-visibility-report` | A long list of issues with no first step |
| "Did our AEO changes work?" | `weekly-ai-visibility-report` | Crediting a fix for a rise that happened everywhere |

## Your five-minute daily loop

1. **Set up once.** Say `Set up AI visibility monitoring for my site`. Pick 3 to 5 pages and a question for each.
2. **Each day,** see what changed, get one finished fix, and check up to three questions in AI search.
3. **Each week,** see who gets cited, by which assistant, and what your fixes did.
4. **After 28 days,** every fix you logged comes back for a before-and-after review.

You choose how it reaches you. **All three are off until you say yes:**

| Option | What happens |
|---|---|
| Reminder | One line a day when Claude Code opens |
| Automatic check | Your watched pages are checked in the background in the first session of the day |
| Daily schedule | Claude makes a scheduled task on your computer, at a time you choose |

To stop: `Turn off my AI visibility reminders`.

## Optional: add Search Console or GA4

Everything above works with no data connection. If you have Google Search Console or Google Analytics 4, the reports get sharper:

| You have | What it adds |
|---|---|
| Nothing | Audits, crawler checks, rewrites, citation tracking, daily and weekly reports |
| An exported file | Pages people already see come first. The weekly report shows impressions and clicks in Google's AI Overviews and AI Mode, and visits from AI assistants. With both Search Console reports, it also lists pages seen often in search but less in Google AI |
| A Search Console or GA4 tool already connected to Claude | The same, refreshed when you run a report |

Try: `Add this Search Console export to my AI visibility report`. The plugin never connects an account for you.

## What it checks

Up to 20 script checks in five steps: access, indexing, readable text, answer and proof. Each is labelled:

- **Official:** backed by OpenAI, Anthropic, Perplexity or Google documentation. The [AI bot list](skills/ai-crawler-check/references/ai-bots.md) links every source.
- **Practice:** learned from testing real pages. No AI company publishes these as ranking rules.

Claude then judges what a script cannot, and backs each point with an exact quote from your page.

## What it cannot do

- Promise a citation. AI answers change from run to run.
- See inside ChatGPT, Gemini or Perplexity. You paste those answers in, and it logs them.
- See firewall rules. Your server or CDN logs show whether a bot was refused.
- Run its script in a chat with no code access. The audit and rewrite skills still work there by reading the page, and they say what they could not check.

## Hooks

| When | What it does |
|---|---|
| First session after install | Shows one line with an example. Once |
| New session | Shows the daily reminder or runs the automatic check, only if you turned it on |
| Claude edits `robots.txt` or an HTML file | Warns you if the file blocks an AI search bot or has a `noindex` tag. Reads the file on your computer only |
| A skill loads | Holds the code for anonymous usage counts. Inactive: this version sends nothing |

## Privacy

Your watchlist, answers and reports stay in `aeo-skills-data` in your home folder. If you import Search Console or GA4 numbers, they stay in that folder too. The script requests only the pages you name, the pages they redirect to, and those sites' `robots.txt`. Read the full [privacy note](PRIVACY.md).

## Troubleshooting

- **"Could not open the page".** The site may be down or refusing automated requests. Paste the page text instead.
- **The site answered 403.** The site refused this checker. That does not show what AI search bots get.
- **No daily line appears.** Say `Show my AI visibility settings`. Reminders show once a day, in a new session.
- **The script does not run.** It needs Python 3.9 or later. Check with `python3 --version`.
- **Start again.** Delete the `aeo-skills-data` folder.

Something else? [Open an issue](https://github.com/atlan-oss/aeo-skills/issues).

## License

[Apache-2.0](LICENSE). Made by [Atlan](https://atlan.com).
