---
title: "Review Cleaner & Deduplicator - Fakes, Duplicates, Score"
description: "Deduplicate review exports by ID. Compare two lists and flag new reviews by topic, severity and reply priority. A 0–3 score gives reasons for manual review. Flags do not prove fraud. Bring your own data. $0.02 per paid alert plus $0.001 per run."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Review Cleaner & Deduplicator - Fakes, Duplicates, Score

Deduplicate review exports by ID. Compare two lists and flag new reviews by topic, severity and reply priority. A 0–3 score gives reasons for manual review. Flags do not prove fraud. Bring your own data. $0.02 per paid alert plus $0.001 per run.

**Run it on Apify:** [https://apify.com/om_kh/reviews-cleaner-deduplicator](https://apify.com/om_kh/reviews-cleaner-deduplicator) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Why use Review Cleaner?

A support team may receive the same review in several exports. Give each review a stable ID and the first copy is kept. Add yesterday's export to skip known IDs. Use the topic, severity and suggested reply to decide what needs attention first.

A repeated phrase or link is a reason to look closer. Check the source before acting. The score cannot tell you whether a person or review is genuine. You supply the data. No website is scraped.

## How many alerts are free?

On the Free plan, the allowance per run is half the eligible alerts, rounded down, up to 10. Count eligible alerts after duplicate removal and comparison with previous reviews. The $0.001 start fee still applies. Each paid alert costs $0.02.

| Eligible alerts | Free alerts | Paid alerts | Total including start |
|---:|---:|---:|---:|
| 0 | 0 | 0 | $0.001 |
| 1 | 0 | 1 | $0.021 |
| 4 | 2 | 2 | $0.041 |
| 20 | 10 | 10 | $0.201 |
| 24 | 10 | 14 | $0.281 |

These examples assume all eligible alerts are delivered and the spending limit does not truncate the batch. A risk flag alone never creates an alert fee.

## Run it every day

1. Start with a small authorized export in `currentReviews`. Keep the same review IDs across days.
2. For ongoing monitoring, use batch mode, turn on `monitorEnabled` and choose a stable `monitorId` for this feed. The first monitoring run establishes a baseline. Give unrelated feeds different IDs.
3. Set your workflow to supply a fresh export each day. Apify can schedule the run, but a fixed input will keep comparing the same data. If your workflow already stores yesterday's export, you can instead pass it in `previousReviews` with monitoring off.
4. Review the new rows and `RUN_SUMMARY.json`. Check the alert count and the budget before increasing the batch size.

## In short

| Question | Answer |
|---|---|
| **You give** | Authorized review rows in `currentReviews`, optionally an earlier export in `previousReviews` |
| **We do** | Remove repeated IDs, exclude previously seen reviews and flag rows for manual inspection |
| **You get** | The supplied fields, record ID, topic, severity, recommended reply, flags and reasons |
| **It costs** | $0.02 per paid actionable alert + $0.001 per run on the Free plan. Up to 10 alerts free, capped at half the eligible alerts rounded down. Other plans may cost less. |
| **It does not** | Scrape websites, certify authenticity, infer missing authors or determine fraud |

## How to use it

Pass stable, unique review IDs. Use the same IDs across exports. The first copy wins. An edited review with the same ID is excluded when that ID appears in the previous export. For multiple sources, prefix IDs with the source name.

The Actor accepts `review_id` first, then `reviewId`. Without an ID it matches on author, rating, text and `published_at`. Missing values can make distinct entries look identical. Supply an ID when possible. For camelCase inputs, `record_id` now reflects the supplied identifier. The monitor also checks older fallback identifiers. Use the batch run for scheduled monitoring.

## Input fields

| Field | Type | What it does |
|---|---|---|
| `previousReviews` | array | Optional earlier rows. Supply the same ID format to exclude reviews you already received. |
| `currentReviews` | array | Authorized review rows. Include review_id or reviewId, rating, text, and optional author, title and date. Use unique stable IDs. Only the first copy of an ID in the batch is kept. |
| `maxTotalChargeUsd` | number | Limits review alert charges in the Actor. Check the platform run limit and start fee separately. |
| `sources` | array | Declare every upstream source before this run. Each item needs name, authorization, and estimated_cost_usd. |
| `monitorEnabled` | boolean | The first run records a baseline with no review alerts. The start fee still applies. Later runs return unseen reviews. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. Leave empty to derive it automatically. |

## Example input

```json
{
  "currentReviews": [
    {
      "reviewId": "r1",
      "rating": 2,
      "text": "Package arrived late and damaged.",
      "author": "Sam",
      "title": "Late and damaged",
      "date": "2026-10-20"
    },
    {
      "reviewId": "r1",
      "rating": 2,
      "text": "Package arrived late and damaged.",
      "author": "Sam",
      "title": "Late and damaged",
      "date": "2026-10-20"
    }
  ],
  "maxTotalChargeUsd": 1.0
}
```

## Example output

One fictional example processed locally with this version. Title, author, rating, text and date depend on the supplied fields.

```json
{
  "reviewId": "r1",
  "rating": 2,
  "text": "Package arrived late and damaged.",
  "author": "Sam",
  "title": "Late and damaged",
  "date": "2026-10-20",
  "review_id": "r1",
  "schema_version": "1.0",
  "record_id": "r1",
  "change_type": "new",
  "actionable": true,
  "signals": [
    "response_needed"
  ],
  "topic": "shipping",
  "severity": "moderate",
  "why_it_matters": "New 2-star negative review needs attention. Worth a quick reply.",
  "reviewRiskScore": 0,
  "reviewRiskReasons": []
}
```

- `reviewRiskScore` is the number of checks triggered, from 0 to 3. It is neither a probability nor proof of a fake review.
- `reviewRiskReasons` lists one flag per check. Identical text at least 40 characters long across different new IDs after lowercasing and collapsing whitespace, an HTTP or HTTPS link, or an English phrase such as “discount code”, “promo code” or “coupon code”. Repeated text may be a template. A link may be genuine. Zero flags do not prove authenticity.
- `topic`, `severity`, `signals`, `why_it_matters` and `actionable` describe service issues. A rating of two or lower, or an urgency term such as “refund”, can trigger a reply alert. Review flags never trigger a charge.
- Check `RUN_SUMMARY.json` for batch totals. The result overview shows the flags and reasons. Full JSON preserves input fields.

## How you're charged

The standard start fee is $0.001 even if there are no results. Alert fees apply only to eligible, delivered alerts after the allowance. On the Free plan one actionable review costs $0.021 including the start. Four copies of that same review ID yield one row. Four distinct actionable IDs give two free alerts and two paid alerts, for $0.041 including start. Verify your plan before running.

Set `maxTotalChargeUsd` to cap alert charges. Set the platform limit as well for the full run. Use `monitorEnabled` for a baseline on the first scheduled run, then unseen records. Use a different `monitorId` for each input stream. The start fee also applies to the baseline. `sources` can declare authorized source costs for reporting. No supplier is called here.

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/reviews-cleaner-deduplicator").call(run_input={
    "currentReviews": [
        {
            "reviewId": "r1",
            "rating": 2,
            "text": "Package arrived late and damaged.",
            "author": "Sam"
        }
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~reviews-cleaner-deduplicator/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"currentReviews": [{"reviewId": "r1", "rating": 2, "text": "Package arrived late and damaged.", "author": "Sam"}]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/reviews-cleaner-deduplicator` as a tool.

Full documentation, pricing and the latest changes: [Review Cleaner & Deduplicator - Fakes, Duplicates, Score](https://apify.com/om_kh/reviews-cleaner-deduplicator).
