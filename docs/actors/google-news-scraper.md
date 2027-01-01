---
title: "Google News Scraper - Headlines, Source, Date, API"
description: "Monitor brand mentions with the Google News scraper API. Search by keyword, topic, location or date. Check original links, publisher domains and publication times by language and country. No Google News API key required. $1.50 per 1,000 articles."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Google News Scraper - Headlines, Source, Date, API

Monitor brand mentions with the Google News scraper API. Search by keyword, topic, location or date. Check original links, publisher domains and publication times by language and country. No Google News API key required. $1.50 per 1,000 articles.

**Run it on Apify:** [https://apify.com/om_kh/google-news-scraper](https://apify.com/om_kh/google-news-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Trace a headline back to the publisher

Use the source domain and publication time to group coverage. Headlines alone cannot establish independent sources.

**Key results**

**Title** (`title`) · **Open source** (`url`) · **Published** (`published_at`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`author`, `country`, `headline`, `language`, `publishedTimestamp`, `queryType`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `resultRank`, `sourceUrl`, `text`, `sourceDomain`

## Try this example

**[Build a publisher list for a news briefing](https://apify.com/om_kh/google-news-scraper/examples/google-news-single-topic-search)**

Replace artificial intelligence with your topic. Group stories by publisher and inspect the original links before counting independent coverage.

**Fields to compare**

`title` · `sourceDomain` · `sourceUrl` · `published_at`

**How can I avoid counting syndicated stories twice?**

Compare the publisher URLs and headlines. Multiple articles can repeat one announcement, so check the source before treating each as independent reporting.

## In short

| | |
|---|---|
| **You give** | Searches (a brand, a company, a person, a topic), Google News sections, or cities for local news |
| **We do** | Read Google News' own feeds and, on request, the publisher's page |
| **You get** | One row per article: headline, publisher, publication date and link; option: the publisher's own link, picture, summary and author |
| **It costs** | **$1.50 per 1,000 articles**, no start fee. A search with no result costs nothing; the first result of every run is free. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Give the full article text. Above 100 articles a search is cut into date windows (one day at the smallest) |
| **What others don't do** | Gives the publisher's own link, not a Google redirect, with up to 5,000 articles per search in any country and language, with no API key. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `queries` | array | Keywords, brands, companies or people to search on Google News, one per line. Default: `["openai", "electric vehicles"]`. |
| `topics` | array | Google News sections of the chosen country edition: the headlines Google shows there right now. |
| `locations` | array | Cities or regions: Montreal, Texas, Lyon. |
| `topicUrls` | array | Any news.google.com topic, section, publication or search link: its articles are returned. |
| `country` | string | Two-letter country code of the Google News edition, e.g. US, GB, FR, DE, IN, BR, CA. Default: `"US"`. |
| `language` | string | Two-letter language code of the edition, e.g. en, fr, de, es, pt. Default: `"en"`. |
| `timeRange` | string | Only articles from the last hour/day/week/month/year (Google's own 'when:' filter). |
| `dateFrom` | string | YYYY-MM-DD. |
| `dateTo` | string | YYYY-MM-DD, included. |
| `maxArticlesPerQuery` | integer | Google News gives 100 articles per search. Default: `100`. |
| `sourceDomains` | array | Domains to keep: reuters.com, bbc.com, lemonde.fr. |
| `excludeDomains` | array | Domains to leave out. |
| `decodeUrls` | boolean | Google News links point to news.google.com. Default: `false`. |
| `includeArticleDetails` | boolean | Open each article's page for its picture, summary, author and site name. Default: `false`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Google News official RSS feed (first-party, no th`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "CBMiogFBVV95cUxQRXdjM1lJeFg0SF9wQ1FfYVpqMzZfY2R4aVhqaHVRT252Q2lZMm5QVTc3TDlkR3pCWG8yR3FPOTQxak1SUk4zVkhYaUhXdk9TbVhwcXhKSXU2SUw1OEZRNGpxS...",
  "query_id": "openai",
  "title": "An OpenAI Model Spent Ethereum Without Permission. Here's What That Means For Crypto Investors. - Yahoo Finance",
  "url": "https://news.google.com/rss/articles/CBMiogFBVV95cUxQRXdjM1lJeFg0SF9wQ1FfYVpqMzZfY2R4aVhqaHVRT252Q2lZMm5QVTc3TDlkR3pCWG8yR3FPOTQxak1SUk4z...",
  "text": "An OpenAI Model Spent Ethereum Without Permission. Here's What That Means For Crypto Investors. Yahoo Finance",
  "author": "(hidden here)",
  "published_at": "2026-10-24T21:26:00+00:00",
  "headline": "An OpenAI Model Spent Ethereum Without Permission. Here's What That Means For Crypto Investors.",
  "sourceUrl": "https://finance.yahoo.com",
  "sourceDomain": "finance.yahoo.com",
  "publishedTimestamp": 1792877160,
  "resultRank": 1,
  "queryType": "search",
  "country": "US",
  "language": "en"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/google-news-scraper").call(run_input={
    "queries": [
        "openai",
        "electric vehicles"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~google-news-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["openai", "electric vehicles"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/google-news-scraper` as a tool.

Full documentation, pricing and the latest changes: [Google News Scraper - Headlines, Source, Date, API](https://apify.com/om_kh/google-news-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review title, published_at. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
