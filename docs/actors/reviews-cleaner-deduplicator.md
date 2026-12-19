---
title: "Review Cleaner & Deduplicator - Fakes, Duplicates, Score"
description: "Compare two review exports and keep one row per new review ID. See topic, severity, reply priority and a 0–3 score with reasons for manual review. The score is not proof of a fake. Bring your own data. $0.02 per paid alert plus $0.001 per run."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Review Cleaner & Deduplicator - Fakes, Duplicates, Score

Compare two review exports and keep one row per new review ID. See topic, severity, reply priority and a 0–3 score with reasons for manual review. The score is not proof of a fake. Bring your own data. $0.02 per paid alert plus $0.001 per run.

**Run it on Apify:** [https://apify.com/om_kh/reviews-cleaner-deduplicator](https://apify.com/om_kh/reviews-cleaner-deduplicator) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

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
