---
title: "TED Europa Tenders Scraper - EU Public Procurement, Winners"
description: "TED Europa tenders scraper: EU public tenders from TED, the official EU journal: open calls with deadline, value, buyer email and documents, plus awards with winners. Filter by keyword, country, CPV, buyer, procedure, nature, value, date. $1.50 per 1,000 notices. Optional AI summary."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# TED Europa Tenders Scraper - EU Public Procurement, Winners

TED Europa tenders scraper: EU public tenders from TED, the official EU journal: open calls with deadline, value, buyer email and documents, plus awards with winners. Filter by keyword, country, CPV, buyer, procedure, nature, value, date. $1.50 per 1,000 notices. Optional AI summary.

**Run it on Apify:** [https://apify.com/om_kh/eu-tenders-scraper](https://apify.com/om_kh/eu-tenders-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 20 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Keywords, countries, CPV codes and dates |
| **We do** | Read TED, the official journal of EU public procurement, through its official API |
| **You get** | One row per notice: open calls with deadline, estimated value, buyer email, documents and submission links; contract awards with the winning companies, their emails and the contract value |
| **It costs** | $1.50 per 1,000 notices + $0.001 per run. Up to 20 notices per run are exempt from the result fee (at most half, rounded down); a query TED rejects is never charged. No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Cover tenders below the EU thresholds (those are on each country's own portal), or return more than 15,000 notices per query |
| **What you also get** | The TED codes in plain words, the date to ask to take part when there is no tender date, winners with phone and website, optional AI summary. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | Words searched in the full notice text (any language), e.g. software, cleaning, construction. Default: `["software"]`. |
| `countries` | array | Two-letter codes of the buying country, e.g. FR, DE, IT, ES, NL, PL, IE. Default: `["FR", "DE"]`. |
| `cpvCodes` | array | EU procurement categories. |
| `buyerName` | string | Part of the buyer's name, e.g. Ministère, Bundesamt, Comune di. |
| `procedureTypes` | array | Keep only these procedures. |
| `contractNatures` | array | Keep only these kinds of contract. |
| `minValue` | integer | Keep only notices whose estimated or awarded value is at least this amount. |
| `maxValue` | integer | Keep only notices whose estimated or awarded value is at most this amount. |
| `noticeKind` | string | Open calls for tenders, contract awards (with winners), planned (prior information), or all. Default: `"all"`. |
| `onlyOpenDeadlines` | boolean | Keep only calls you can still answer: the date to submit the tender, or to ask to take part, is today or later. Default: `false`. |
| `publishedLastDays` | integer | 1 = published today, 7 = the last 7 days. |
| `publishedAfter` | string | YYYY-MM-DD. |
| `publishedBefore` | string | YYYY-MM-DD. |
| `language` | string | Preferred language for titles and descriptions when available (otherwise the original language). Default: `"en"`. |
| `includeLotDetails` | boolean | Adds two lists to each notice: lots (number, title, estimated value) and winnerDetails (name, country, city, company ID, email, phone, website). Default: `false`. |
| `maxNotices` | integer | Newest first, 1 to 15,000. Default: `100`. |
| `customQuery` | string | A TED expert query that replaces the filters above, e.g. FT~"cloud" AND buyer-country IN (FRA) AND publication-date>=20260901. |
| `analyzeWithAi` | boolean | Add an ai object to each notice: plain summary, deliverables, and a 0-100 fit score with a recommended action when you describe your company below. Default: `false`. |
| `anthropicApiKey` | string | Needed only for the AI analysis. |
| `aiModel` | string | Claude model ID, e.g. claude-opus-5-5 (default), claude-sonnet-5-5 or claude-haiku-4-5 for a lower cost. Default: `"claude-opus-5-5"`. |
| `maxAiRows` | integer | The AI reads at most this many results per run (1 to 500), to keep your model bill predictable. Default: `100`. |
| `businessProfile` | string | What your company sells or does, e.g. 'Cloud infrastructure and DevOps consulting for public bodies, 40 people, France and Belgium'. |
| `maxTotalChargeUsd` | number | Optional hard cost cap for this run. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "input_ref": "901402-2026",
  "noticeId": "901402-2026",
  "title": "Germany – IT services: consulting, software development, Internet and support – Einführung On-Premise KI-Plattform",
  "category": "IT services: consulting, software development, Internet and support",
  "description": "Einführung einer On-Premise KI-Plattform inkl. Hardware-Infrastruktur und anschließende Erweiterung um spezifische KI-Anwendungsfälle...",
  "noticeType": "cn-standard",
  "noticeTypeLabel": "Call for tenders",
  "isCorrection": false,
  "procedureType": "neg-w-call",
  "procedureLabel": "Negotiated, with a call: ask to take part first",
  "contractNature": "services",
  "publicationDate": "2026-12-24",
  "deadline": "2027-01-25",
  "deadlineTime": "10:00",
  "deadlineFor": "ask to take part",
  "daysLeft": 30,
  "buyerName": "EWN Entsorgungswerk für Nuklearanlagen GmbH",
  "buyerCountry": "DEU",
  "buyerCountryName": "Germany",
  "buyerCity": "Rubenow",
  "buyerPostCode": "17509",
  "buyerPhone": "(hidden here)",
  "buyerEmail": "(hidden here)",
  "buyerWebsite": "https://www.ewn-gmbh.de",
  "estimatedValue": 784000.0,
  "estimatedValueCurrency": "EUR",
  "totalValue": 784000.0,
  "totalValueCurrency": "EUR",
  "contractDuration": "48 months",
  "isFrameworkAgreement": false,
  "lotCount": 1,
  "cpvCodes": [
    "72000000",
    "30200000",
    "48211000"
  ],
  "placeOfPerformance": [
    "DE80N",
    "DEU"
  ],
  "placeCities": [
    "Rubenow"
  ],
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/eu-tenders-scraper").call(run_input={
    "keywords": [
        "software"
    ],
    "countries": [
        "FR",
        "DE"
    ],
    "noticeKind": "open",
    "maxNotices": 50
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~eu-tenders-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["software"], "countries": ["FR", "DE"], "noticeKind": "open", "maxNotices": 50}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/eu-tenders-scraper` as a tool.

Full documentation, pricing and the latest changes: [TED Europa Tenders Scraper - EU Public Procurement, Winners](https://apify.com/om_kh/eu-tenders-scraper).
