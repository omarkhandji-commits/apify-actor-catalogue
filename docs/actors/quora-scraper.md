---
title: "Quora Search Scraper - Questions, Answers, Views by Keyword"
description: "Quora search scraper: question, URL, answer text, author, views and date by keyword, or only the unanswered questions, most followed first. JSON, CSV, Excel or API. No login. For audience research, content ideas and SEO. $0.50/1K questions and answers."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Quora Search Scraper - Questions, Answers, Views by Keyword

Quora search scraper: question, URL, answer text, author, views and date by keyword, or only the unanswered questions, most followed first. JSON, CSV, Excel or API. No login. For audience research, content ideas and SEO. $0.50/1K questions and answers.

**Run it on Apify:** [https://apify.com/om_kh/quora-scraper](https://apify.com/om_kh/quora-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Keywords (2 to 4 words each), or Quora question links |
| **We do** | Search Quora for answers, questions, or questions with their answers, over the period you choose |
| **You get** | One row per result. Answer: question, text, author, upvotes, views, shares, comments, date and link. Question: title, number of answers, followers, date and link. Plus every field the supplier returns (`source_data`). **Added by us:** a search for the questions nobody has answered yet, most followed first |
| **It costs** | $0.50 per 1,000 questions and answers + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `blackfalcondata/quora-scraper` that this robot runs for you, at its own price (about $0.80 per 1,000 results read + $0.005 per keyword or link). Up to 10 results per run are exempt from this Actor’s result fee, capped at half the results rounded down. With three results, one is free and two are billed. Run fees still apply. Supplier charges are separate. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Quora or post answers. Question rows have no author, text or views: the supplier's search does not give them |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | One search per line. |
| `questionUrls` | array | Quora question links, one per line: you get the answers of each one. |
| `maxItems` | integer | How many results to deliver for each keyword or link. Default: `20`. |
| `contentType` | string | Answers: one row per answer, with its text, author, upvotes and views. Default: `"answers"`. |
| `answersPerQuestion` | integer | Only for questions with their answers. Default: `3`. |
| `unansweredOnly` | boolean | Keep only the questions nobody has answered, most followed first. Default: `false`. |
| `timeFilter` | string | Only results from this period. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | The most this Actor's own fee may reach in this run. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run saves a baseline without result fees, but monitoring and start fees can still apply. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "https://www.quora.com/What-is-the-best-project-management-tool/answer/(hidden here)",
  "query_id": "project management software",
  "record_type": "answer",
  "title": "What is the best project management tool?",
  "url": "https://www.quora.com/What-is-the-best-project-management-tool/answer/(hidden here)",
  "text": "When deciding which work management tool to use, there are several important criteria when selecting the perfect fit for you/your ...",
  "author": "(hidden here)",
  "published_at": "2020-05-11T15:10:51.211Z",
  "score": 726,
  "views": 37241860,
  "shares": 34,
  "comments": 113,
  "isMachineAnswer": false,
  "question_url": "https://www.quora.com/What-is-the-best-project-management-tool",
  "question_questionId": "749677",
  "unanswered": false
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/quora-scraper").call(run_input={
    "keywords": [
        "project management software"
    ],
    "maxItems": 20
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~quora-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["project management software"], "maxItems": 20}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/quora-scraper` as a tool.

Full documentation, pricing and the latest changes: [Quora Search Scraper - Questions, Answers, Views by Keyword](https://apify.com/om_kh/quora-scraper).
