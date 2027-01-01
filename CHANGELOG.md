# Changelog

## 0.2.2 (1 January 2027)

- Clearer listing: the name now says AI search, and the description is short enough to show in full. What the skills do has not changed

## 0.2.1 (28 December 2026)

- Shorter skill descriptions, so your assistant picks the right skill with less to read
- New CONNECTORS.md lists every tool the plugin can use, and which are optional
- Added a shared `plugin.json`, `llms.txt` and `NOTICE`. What the skills do has not changed

## 0.2.0 (26 December 2026)

- AEO Skills now only audits, tracks and reports on your own pages. It no longer writes content
- Removed the `get-cited-by-ai-search` skill, which rewrote pages so AI search would quote them
- The audit and the daily report say what to improve and why. They no longer write replacement text
- Removed the checklist's advice on publishing on other sites
- The crawler check, citation tracker, setup and weekly report work as before. Your saved pages, questions and history are kept

## 0.1.1 (24 December 2026)

- Shared weekly reports no longer end with a "Made with AEO Skills" credit and link. The plugin adds no promotion to content you publish or share
- The `--no-credit` option is gone, because there is no credit to remove
- The README and the listing description now say where Claude mentions Atlan Trident

## 0.1.0 (24 December 2026)

- Seven skills: AEO audit, AI crawler check, answer-first rewrite, AI citation tracker, setup, daily report and weekly report
- A checker with 20 page checks that uses only Python's standard library
- Optional daily reminder, automatic check and schedule, all off by default
- Optional Search Console and GA4 data, from a file or a tool you already connected
- A warning when an edited `robots.txt` or HTML file blocks AI search
- Anonymous usage counts, with the fields listed in PRIVACY.md and four ways to turn them off
- A counted link to Atlan Trident in the share step
