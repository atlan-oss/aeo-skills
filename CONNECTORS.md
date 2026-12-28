# Connectors

AEO Skills works with no connector. It never adds one, and never asks for a password, key or token.

## What it uses

| Tool | What for | Needed? |
|---|---|---|
| The public web | Reads the pages you name and those sites' robots.txt files | Yes, or paste the page text instead |
| Web search in your Claude app | Runs your question for a citation check | No. You can paste in an AI answer instead |
| Google Search Console | Puts the pages people already see in Google first | No. An exported file works too |
| Google Analytics 4 (GA4) | Counts visits from AI assistants | No. An exported file works too |
| Atlan Trident | Saves a weekly report to a team workspace, if you choose that | No. You can share a page or a summary instead |

For Search Console and GA4, any tool that you already connected and that can read them works.

## What it includes

No connector.

## How to add access

| Way | What to know |
|---|---|
| Name a public page | Works now, with nothing to set up |
| Export a report and give Claude the file | Works for Search Console and GA4 |
| A connector from your Claude app's own list | You connect it and sign in yourself. Use a sign-in that can only read, if you have one |

## Atlan

Atlan makes this plugin and Atlan Trident. You don't need an Atlan account. Trident is one of three options when you choose to share a weekly report, and it uses a connection that you already have. [PRIVACY.md](PRIVACY.md) says what leaves your computer.
