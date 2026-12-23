# AEO checklist

Use this when the script cannot run, or when the user wants the full list. Each item says what it rests on.
**Official** means a vendor's own documentation. **Practice** means learned from testing real pages; no AI company publishes it as a ranking rule.

## 1. Choose the question (practice)

- One page answers one real question, in the words people type.
- Ask that question in three or four assistants. Open the pages they cite: the title often shows that a source is about something else.
- Definitions and comparisons are easier for a company page to win. For "how to use product X", assistants often go to product X's own documentation.
- If two of your pages answer the same question, choose one and link the other to it.
- Refresh a page when it already answers the question. Write a new one when the question is different from the page's title and H1.

## 2. Access and indexing (official)

- robots.txt allows OAI-SearchBot, Claude-SearchBot, PerplexityBot and Googlebot.
- The page returns 200 and has no `noindex`.
- `nosnippet` and `max-snippet:0` are absent. Google says a page must be indexed and eligible for a snippet to appear in AI features.
- The main text is in the HTML the server sends. Google notes that not all bots can run JavaScript.
- Practice: the canonical tag points to the page itself. Check that a firewall or CDN is not blocking these bots; only your logs show that.

## 3. The first 100 words (practice)

- The title, H1 and URL carry the question's own words.
- The first two or three sentences answer the question completely. The first is short.
- It reads like a reference entry, not an advert.
- It names real things: standards, tools, organisations.
- One sentence ties evidence to you by name: "Example Co's 2026 survey of 400 teams found...". This helps an assistant name you as well as link you.
- No warm-up, no question in place of an answer, no "TL;DR" label repeating the text below it.
- Essays may open with a one-line hook. The answer still lands inside 100 words.

## 4. A body worth quoting (practice)

- Every section makes sense alone. Name the subject instead of opening with "This" or "It".
- H2s are the reader's next questions.
- Comparisons sit in a table. Steps sit in a numbered list.
- Every important claim links its original source beside it, not only at the foot of the page.
- Quotes are exact, with a name and a link.
- Something here exists nowhere else: your data, a worked example, a template, a first-hand account.
- "Best tools" pages state how they rank, then follow it, including for your own product.
- The FAQ covers questions the page has not answered yet, in 40 to 70 words each.

## 5. Trust signals (practice)

- A named author, and why they know the subject.
- An honest updated date. Change it only when the content changes. Do the same with a year in the title.
- Images have useful alt text. Links work.

## 6. Beyond your site (practice)

- Look at which sites get cited for your questions: video, forums, review sites, code hosts, documentation. Publish something useful there. Do not post adverts as community answers.
- Keep your product and about pages clear. Questions that name your brand are often answered from them.

## 7. Measure (practice)

- Ask the same fixed questions on a schedule, in the same assistants.
- Record *cited* (your site is in the sources) and *named* (your brand is in the text) separately. They move independently.
- Judge a rate over many answers. One answer proves nothing.
- Change one thing per page, note the date, and compare with questions whose pages you left alone.
- When a page drops out, check access before you rewrite.

## What Google says you do not need (official)

Google states that its AI features need no llms.txt or other special file, no special schema.org markup and no required chunking. Schema can still help ordinary rich results. Other assistants set their own rules.

## Sources, checked December 2026

- Google, AI features and your website: https://developers.google.com/search/docs/appearance/ai-features
- Google, JavaScript SEO basics: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- OpenAI, crawlers: https://developers.openai.com/api/docs/bots
- Anthropic, crawlers: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Perplexity, crawlers: https://docs.perplexity.ai/guides/bots
