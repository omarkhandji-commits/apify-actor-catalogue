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

## Input fields

| Field | Type | What it does |
|---|---|---|
| `previousReviews` | array | Optional earlier rows. |
| `currentReviews` | array | Authorized review rows. Default: `[{"reviewId": "r1", "rating": 2, "text": "Package arrived la`. |
| `maxTotalChargeUsd` | number | Limits review alert charges in the Actor. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Customer-authorized input", "authorization": "cus`. |
| `monitorEnabled` | boolean | The first run records a baseline with no review alerts. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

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

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.
