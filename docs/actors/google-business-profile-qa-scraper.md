---
title: "Google Business Profile Q&A Scraper - Questions, Answers"
description: "Google Business Profile Q&A scraper API. Find unanswered Google Maps questions by location when available. Export dates and answer status. Monitor new questions. No Google login. $0.50 per 1,000 unanswered questions + $0.001 per run + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Google Business Profile Q&A Scraper - Questions, Answers

Google Business Profile Q&A scraper API. Find unanswered Google Maps questions by location when available. Export dates and answer status. Monitor new questions. No Google login. $0.50 per 1,000 unanswered questions + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/google-business-profile-qa-scraper](https://apify.com/om_kh/google-business-profile-qa-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Find questions a business could answer

Check the place ID and read the original question. An empty result does not prove there are no questions on the profile.

**Key results**

**Place id** (`place_id`) · **Question text** (`question_text`) · **Answered** (`answered`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`askDate`, `signals`, `why_it_matters`, `actionable`, `answers_count`, `askedBy_name`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `askedBy_url`, `change_type`, `question`, `question_id`, `schema_version`

## Try this example

**[Review unanswered questions by location](https://apify.com/om_kh/google-business-profile-qa-scraper/examples/vigia-gbp-qa-monitor-quickstart)**

Replace the example place with a location you manage. Check the dates and review unanswered items by place ID before assigning them.

**Fields to compare**

`place_id` · `question_text` · `answered` · `askDate`

**Does an empty result mean every question is answered?**

No. Google may expose limited or historical Q&A data. Check source coverage first. This tool does not post answers.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Google Maps places (business names or links) |
| **We do** | Read the questions and answers on each Google Business Profile |
| **You get** | One row per question: the question, its answers, who answered (owner or public), the date and an unanswered flag, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.50 per 1,000 unanswered questions + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `compass/crawler-google-places` that this robot runs for you, at its own price (about $4 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Google or post answers for you |
| **What others don't do** | Reads only the Questions & Answers of a Google Business Profile (not the whole listing) and marks every unanswered question. Monitor mode returns only new questions since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `placeUrls` | array | Google Maps URLs for the business listing(s) whose public Q&A you want monitored. |
| `currentQuestions` | array | Skip the chained Google Maps fetch and pass Q&A data directly. |
| `previousQuestions` | array | Questions from the prior run; used to identify new ones when not using persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained Google Maps actor", "authorization": "pub`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "question_id": "172ab7a97fe567557afee194",
  "place_id": "ChIJN1t_tDeuEmsRUsoyG83frY4",
  "question_text": "$ taken from my account by Google\nAust pty Ltd  . I did not buy anything. What do I do about it?",
  "answered": false,
  "question": "$ taken from my account by Google\nAust pty Ltd  . I did not buy anything. What do I do about it?",
  "askDate": "8 years ago",
  "askedBy_name": "Ann Soley",
  "askedBy_url": "https://lh3.googleusercontent.com/a-/ALV-UjWkTzVpUspqZgzm7SWCSBVNaq-B7bijQWMcGPXBZujrhtzt-Z05=s120-c-rp-mo-ba12-br100",
  "record_id": "172ab7a97fe567557afee194",
  "change_type": "new",
  "actionable": true,
  "signals": [
    "needs_answer"
  ],
  "why_it_matters": "New customer question posted with no answer yet — reply before it costs you a sale."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/google-business-profile-qa-scraper").call(run_input={
    "placeUrls": [
        "https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~google-business-profile-qa-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"placeUrls": ["https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/google-business-profile-qa-scraper` as a tool.

Full documentation, pricing and the latest changes: [Google Business Profile Q&A Scraper - Questions, Answers](https://apify.com/om_kh/google-business-profile-qa-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by place_id, question_text and review answered. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
