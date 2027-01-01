---
title: "Business Email Finder API - Verify, Score, Confidence"
description: "Verify business emails before importing CRM leads. Find public emails on company websites, check MX records and review source URLs and confidence scores. Delivery is not guaranteed. $0.01 per verified lead + $0.001/run. Up to 5 leads free, capped at half rounded down."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Business Email Finder API - Verify, Score, Confidence

Verify business emails before importing CRM leads. Find public emails on company websites, check MX records and review source URLs and confidence scores. Delivery is not guaranteed. $0.01 per verified lead + $0.001/run. Up to 5 leads free, capped at half rounded down.

**Run it on Apify:** [https://apify.com/om_kh/vigia-lead-quality-api](https://apify.com/om_kh/vigia-lead-quality-api) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Review business contacts with supporting evidence

Check the legal name and source behind a contact. A confidence score does not guarantee delivery.

**Key results**

**Legal Name** (`legal_name`) · **Business Contacts** (`business_contacts`) · **Confidence** (`confidence`) · **Website** (`website`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`evidence`, `entity_type`, `schema_version`. Availability depends on the selected mode and source.

## Try this example

**[Verify public company contacts before CRM import](https://apify.com/om_kh/vigia-lead-quality-api/examples/vigia-lead-quality-api-quickstart)**

Start with the sample website. Review the evidence for each address and keep company-level contacts supported by a source page.

**Fields to compare**

`website` · `business_contacts` · `confidence` · `evidence`

**Does a mail server check guarantee delivery?**

No. It checks the mail setup for the domain. Confirm the evidence and whether you have permission to use each contact.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 5 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Company website addresses (up to 100 per run) |
| **We do** | Read the page you give, then up to 3 contact, about or support pages of the same site, and check that the domain can receive mail |
| **You get** | One row per company, with up to 20 business emails found on its site: a confidence score, mail-server check, role type and the source where each was found |
| **It costs** | $0.01 per verified lead + $0.001 per run. Only verified leads are charged; up to 5 are free per run, capped at half rounded down. The $0.001 start fee applies. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Send emails for you |
| **What others don't do** | Verified emails with a confidence score, MX check, role type and evidence source, and you are charged only for verified leads. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `websiteUrls` | array | Company websites or contact pages, up to 100 per run. |
| `candidates` | array | Optional pre-collected candidates. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Customer CRM export", "authorization": "customer_`. |
| `monitorEnabled` | boolean | The first monitored run sets a baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |
| `maxTotalChargeUsd` | number | Hard cap for qualified-lead events. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "74cdb620132a538f2ddaee5c",
  "entity_type": "company",
  "legal_name": "basecamp.com",
  "website": "https://basecamp.com",
  "business_contacts": [
    {
      "email": "(hidden here)",
      "kind": "published_business",
      "verification_level": "mx_valid",
      "isDeliverable": true,
      "isDisposable": false,
      "isRoleAccount": false,
      "isSafeToSend": true,
      "source_url": "https://basecamp.com"
    }
  ],
  "confidence": 0.9
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/vigia-lead-quality-api").call(run_input={
    "websiteUrls": [
        "https://basecamp.com",
        "https://www.python.org/about/help/"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~vigia-lead-quality-api/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"websiteUrls": ["https://basecamp.com", "https://www.python.org/about/help/"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/vigia-lead-quality-api` as a tool.

Full documentation, pricing and the latest changes: [Business Email Finder API - Verify, Score, Confidence](https://apify.com/om_kh/vigia-lead-quality-api).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by website and review confidence, business_contacts. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
