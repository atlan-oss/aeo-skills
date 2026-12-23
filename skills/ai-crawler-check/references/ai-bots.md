# AI bots, by purpose

From each vendor's own documentation, checked December 2026. Names change, so open the source before a large robots.txt change.

| Bot | Vendor | Purpose | What blocking it does |
|---|---|---|---|
| OAI-SearchBot | OpenAI | ChatGPT search | Site is not shown in ChatGPT search answers. It may still appear as a plain link |
| GPTBot | OpenAI | Model training | Content is not used to train OpenAI's models |
| ChatGPT-User | OpenAI | Opens a page when a person asks | Not used to decide search inclusion. robots.txt may not apply |
| Claude-SearchBot | Anthropic | Search quality and indexing | May reduce visibility and accuracy in Claude's search results |
| ClaudeBot | Anthropic | Model training | Future content is left out of training data |
| Claude-User | Anthropic | Opens a page when a person asks | Claude cannot fetch the page for that person |
| PerplexityBot | Perplexity | Shows and links sites in search. Not used for training | Site may not be shown in Perplexity results |
| Perplexity-User | Perplexity | Opens a page when a person asks | Generally ignores robots.txt |
| Googlebot | Google | Google Search, including AI Overviews and AI Mode | Removes crawling for all of Google Search |

## How a rule is chosen

1. A bot uses the group that names it. Only if none does, it uses `User-agent: *`. The two are not added together.
2. Inside the group, the longest matching path wins. If an Allow and a Disallow are equally long, Allow wins.
3. `*` matches any characters. `$` marks the end of the path.
4. No robots.txt (404) means nothing is blocked by it.

## Allow search, refuse training

```
User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: PerplexityBot
Allow: /

User-agent: GPTBot
User-agent: ClaudeBot
Disallow: /
```

A named group replaces the `*` group for that bot. If `*` hides private folders, repeat those Disallow lines in the named groups.

## Sources

- https://developers.openai.com/api/docs/bots
- https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- https://docs.perplexity.ai/guides/bots
- https://developers.google.com/search/docs/appearance/ai-features
- Rule matching: https://www.rfc-editor.org/rfc/rfc9309
