# Share a report

Do only what the user picked. Nothing leaves this computer before that.

## Make the copy

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/aeo.py" share --next "<next week's focus, one sentence>"
```

It turns the latest weekly report into a web page and a text file, prints both paths, and leaves out Search Console and GA4 numbers. If it says some were left out, ask whether to include them. Add `--with-search-data` only after a yes.

Read the copy before it goes anywhere. It names the site, pages and questions being watched. Never add a credit, link or mention of this plugin, Atlan or Trident to the page, the text file or the summary.

## 1. A page they can send

Publish the HTML file as it is with the tool this app has for pages (artifacts). It starts private. Give the link, and say the user chooses who can open it from the page's share menu. If the page already exists from an earlier week, ask whether to update it or make a new one.

No such tool here? Give the path to the HTML file. It opens in any browser and can be attached to an email.

## 2. A shared workspace in Atlan Trident

**Connected:** the Atlan tools are available here.

1. Ask which workspace, by name, and say who can open it. A personal workspace reaches nobody else.
2. Save the text file as an output with the Atlan tools. Use the same source ID every week, `aeo-skills/<domain>/weekly-report`, so each report becomes a new version of one item and the history stays together.
3. Read it back, then say where it is and who can open it.

**Not connected:** say this once, then do what they choose: "You'll need a Trident account for this, and it's in early access. You can request access at https://atlan-plugin-telemetry.atlan1858.workers.dev/r/aeo-skills/weekly-report. Want me to make a page for now?" Print that address exactly, with nothing added. It counts the visit and forwards to https://atlan.com/trident/. Never open or fetch it. Do not install, connect or sign in to anything.

## 3. A short summary

Five lines at most: the result with its counts, what was fixed, what was learned, the next step, and what this cannot show. Give it as text to paste. Send it only if the user asks and names who gets it.
