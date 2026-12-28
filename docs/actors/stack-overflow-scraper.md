---
title: "Stack Overflow Scraper - Questions, Answers, Vote Count"
description: "Stack Overflow scraper for every Stack Exchange site: search by text or tag, fetch questions by id, sort by date, votes or activity, add the answers. Up to 2,500 per search. Official Stack Exchange API, no page layout to break. $2 per 1,000 questions."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Stack Overflow Scraper - Questions, Answers, Vote Count

Stack Overflow scraper for every Stack Exchange site: search by text or tag, fetch questions by id, sort by date, votes or activity, add the answers. Up to 2,500 per search. Official Stack Exchange API, no page layout to break. $2 per 1,000 questions.

**Run it on Apify:** [https://apify.com/om_kh/stack-overflow-scraper](https://apify.com/om_kh/stack-overflow-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Keywords, tags (one or several at once) or question links, on Stack Overflow or any Stack Exchange site |
| **We do** | Read the official Stack Exchange API |
| **You get** | One row per question: title, text, link, votes, views, answer count, accepted answer or not, tags, author, dates; option: every answer and the best answer, in plain text or Markdown |
| **It costs** | $2 per 1,000 questions + $0.001 per run. Optional scheduled monitoring: +$0.002 per check (one-off runs never pay it). Up to 10 results per run are exempt from this Actor’s result fee, capped at half the results rounded down. With three results, one is free and two are billed. Run fees still apply. No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in, vote or post |
| **Good to know** | On 25 December 2026, the same 15-question search took 3.5 seconds here and 3.9 to 9.3 seconds on three other Actors. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `tags` | array | One tag per line, as written on the site (python, reactjs, docker-compose). Default: `["reactjs"]`. |
| `matchAllTags` | boolean | Off: one list per tag. Default: `false`. |
| `excludeTags` | array | Leave out questions that have any of these tags. |
| `searchTerms` | array | Words to look for in questions, one search per line. |
| `questionIds` | array | Specific questions, by number or by link. |
| `site` | string | Where numbers, tags and searches are read: stackoverflow, superuser, serverfault, askubuntu, math, unix... (the name in the site's address, or the address itself). Default: `"stackoverflow"`. |
| `sortBy` | string | Order of the questions. Default: `"newest"`. |
| `maxItems` | integer | 1 to 2,500. Default: `100`. |
| `includeAnswers` | boolean | Add every answer (readable text, score, accepted or not, author, link) in an answers field, and the best one in best_answer. Default: `false`. |
| `includeMarkdown` | boolean | Also give questions and answers in Markdown, with their code blocks. Default: `false`. |
| `dateFrom` | string | YYYY-MM-DD, inclusive. |
| `dateTo` | string | YYYY-MM-DD, inclusive. |
| `minScore` | integer | Keep only questions with at least this score. |
| `answeredOnly` | boolean | Keep only questions that have an accepted answer. Default: `false`. |
| `apiKey` | string | Without a key Stack Exchange allows about 300 calls a day per address, which is enough for most runs. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Stack Exchange official API (first-party)", "auth`. |
| `monitorEnabled` | boolean | The first monitored run saves a baseline without result fees, but monitoring and start fees can still apply. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "80024503",
  "query_id": "tag:reactjs",
  "title": "Clerk components aren't rendering",
  "url": "https://stackoverflow.com/questions/80024503/clerk-components-arent-rendering",
  "text": "I've recently been in need of authentication in my project and decided to use Clerk. I went though their documents and followed ea...",
  "author": "(hidden here)",
  "published_at": "2026-12-24T07:29:13+00:00",
  "score": -3,
  "question_id": "80024503",
  "tags": [
    "reactjs",
    "clerk"
  ],
  "answer_count": 2,
  "is_answered": true,
  "view_count": 143,
  "accepted_answer_id": null,
  "author_reputation": "(hidden here)",
  "site": "stackoverflow",
  "has_accepted_answer": false,
  "last_activity_at": "2026-12-24T12:18:08Z",
  "last_edited_at": "2026-12-24T08:41:34Z",
  "comment_count": 0,
  "up_votes": 0,
  "down_votes": 3,
  "author_url": "(hidden here)",
  "closed_reason": "Not suitable for this site",
  "license": null,
  "answers": [
    {
      "answer_id": 80024509,
      "score": 2,
      "is_accepted": false,
      "text": "Check your Clerk version first. If you're on v7 or later of @clerk/nextjs, SignedIn and SignedOut don't exist anymore, so use Show...",
      "body": "<p>Check your Clerk version first. If you're on v7 or later of <code>@clerk/nextjs</code>, <code>SignedIn</code> and <code>SignedO...",
      "author": "(hidden here)",
      "author_reputation": "(hidden here)",
      "author_url": "(hidden here)",
      "url": "https://stackoverflow.com/a/80024509",
      "created_at": "2026-12-24T08:51:34Z",
      "last_edited_at": null,
      "license": "CC BY-SA 4.0"
    }
  ],
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/stack-overflow-scraper").call(run_input={
    "tags": [
        "reactjs"
    ],
    "maxItems": 25,
    "includeAnswers": true
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~stack-overflow-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"tags": ["reactjs"], "maxItems": 25, "includeAnswers": true}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/stack-overflow-scraper` as a tool.

Full documentation, pricing and the latest changes: [Stack Overflow Scraper - Questions, Answers, Vote Count](https://apify.com/om_kh/stack-overflow-scraper).
