---
title: "Twitter Keyword Scraper & Monitor - X Posts, Likes, Replies"
description: "Search X (Twitter) by keyword. Review text, links, authors, dates where available and reasons for possible buying signals. No login or X API key. A search may return no matches. $0.32 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Twitter Keyword Scraper & Monitor - X Posts, Likes, Replies

Search X (Twitter) by keyword. Review text, links, authors, dates where available and reasons for possible buying signals. No login or X API key. A search may return no matches. $0.32 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/twitter-x-search-scraper](https://apify.com/om_kh/twitter-x-search-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#twitter-x-search-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Check timestamp and published_at before filtering by day. A keyword search can return no posts. Supplied currentItems also receive rule-based buying signals. Supplied messages do not demonstrate live search coverage.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Read the original post before qualifying a lead

Use text and URL together. The three example posts were supplied without dates. A separate live query returned no posts. Check the source before using a time filter.

**Key results**

**Text** (`text`) · **Replies** (`replyCount`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

## Try this example

**[Spot requests for alternatives on X](https://apify.com/om_kh/twitter-x-search-scraper/examples/vigia-x-keyword-monitor-quickstart)**

Replace OpenAI with your product or category. Sort by signal score and review the original conversation before counting an opportunity.

**Fields to compare**

`text` · `buying_signal_type` · `buying_signal_score` · `buying_signal_reason` · `url`

**Is a high score a confirmed buyer?**

No. A complaint can be a request for support. Review the linked post and count only explicit requests for a product or alternative.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Keywords, hashtags or X search queries |
| **We do** | Search X (Twitter), then clean and check every post |
| **You get** | One row per post: text, link, author, likes, reposts, replies and date, as JSON, CSV or Excel, plus every field the supplier returns (`source_data`). **Added by us:** a buying signal on every post (looking for a tool, leaving a competitor, complaining) with a short plain-English reason |
| **It costs** | $0.32 per 1,000 posts. Apify also bills the supplier Actor this robot runs for you, at its own price (about $0.15 per 1,000), so about **$0.47 per 1,000 in total**. When that supplier is busy, a second one (`apidojo/tweet-scraper`, about $0.40 per 1,000) answers instead, so about $0.72 in total. Up to 10 results per run are exempt from the result fee (at most half, rounded down) |
| **It does not** | Sign in to X or need an X API key |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | Brand, product or keyword phrases to monitor across X/Twitter search. |
| `maxResults` | integer | How many results to read for each search: 1 to 500. Default: `20`. |
| `sortBy` | string | Newest first, top posts, or both without duplicates. Default: `"Latest"`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "2114106678157459532",
  "query_id": "your brand",
  "url": "https://x.com/hallwayhighway/status/2114106678157459532",
  "text": "@piersmorgan Let's just remember who you had on your show after allegations. Fiona Harvey, Kevin Spacey, Russell Brand, Cuba Gooding Jr,...",
  "author": "(hidden here)",
  "published_at": "1792877284000",
  "timestamp": 1792877284000,
  "conversationId": "2114085104536699014",
  "replyCount": 0,
  "quoteCount": 0,
  "repostCount": 0,
  "favouriteCount": 0,
  "author_userId": "(hidden here)",
  "author_screenName": "(hidden here)",
  "author_profileImageUrl": "(hidden here)",
  "buying_signal": false,
  "buying_signal_type": null,
  "buying_signal_score": 0,
  "buying_signal_reason": null,
  "looking_for_tool": false,
  "leaving_competitor": false,
  "complaint": false
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/twitter-x-search-scraper").call(run_input={
    "keywords": [
        "openai",
        "anthropic"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~twitter-x-search-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["openai", "anthropic"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/twitter-x-search-scraper` as a tool.

Full documentation, pricing and the latest changes: [Twitter Keyword Scraper & Monitor - X Posts, Likes, Replies](https://apify.com/om_kh/twitter-x-search-scraper).
