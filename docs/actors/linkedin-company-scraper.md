---
title: "LinkedIn Company Info Scraper - Employee Count, Size, HQ"
description: "Check company headcount with the LinkedIn company scraper API. Compare industry, size range, headquarters, followers and websites. Review recent posts when available. No LinkedIn login or cookies. $3 per 1,000 companies plus $0.001 per run. No separate supplier fee."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# LinkedIn Company Info Scraper - Employee Count, Size, HQ

Check company headcount with the LinkedIn company scraper API. Compare industry, size range, headquarters, followers and websites. Review recent posts when available. No LinkedIn login or cookies. $3 per 1,000 companies plus $0.001 per run. No separate supplier fee.

**Run it on Apify:** [https://apify.com/om_kh/linkedin-company-scraper](https://apify.com/om_kh/linkedin-company-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Qualify a company before a CRM update

Confirm the domain and look at both size measures. The stated range and profile employee count are different from verified payroll.

**Key results**

**Company name** (`companyName`) · **Website** (`website`) · **Company size** (`companySize`) · **Employee count** (`employeeCount`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`description`, `followerCount`, `foundedYear`, `headquarters`, `industry`, `latestPostDate`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `latestPostLikes`, `latestPostText`, `linkedinUrl`, `address_city`, `address_country`
- `address_postalCode`, `address_region`, `address_street`, `affiliatedPages_count`, `affiliatedPages_name`
- `affiliatedPages_url`, `bio`, `change_type`, `city`, `country`
- `coverImageUrl`, `dataSource`, `followers`, `latestPostId`, `latestPostUrl`
- `latestPosts_count`, `latestPosts_text`, `latestPosts_url`, `latest_post_id`, `locations_count`
- `logoUrl`, `officeAddresses`, `organizationType`, `platform`, `postalCode`
- `profile_id`, `recentPostUrls`, `region`, `searchInput`, `similarPages_count`
- `similarPages_name`, `similarPages_url`, `street`, `tagline`, `universalName`
- `username`, `why_it_matters`

## Try this example

**[Check company size before adding a business to your CRM](https://apify.com/om_kh/linkedin-company-scraper/examples/vigia-linkedin-company-monitor-quickstart)**

Start with Stripe. Confirm the website, then compare the company size range with the profile employee count before updating a CRM record.

**Fields to compare**

`companyName` · `website` · `industry` · `companySize` · `employeeCount` · `linkedinUrl`

Both company records in the 9 December 2026 test included a size range, employee count and website. This is a separate sample from the Stripe example.

**Why can the two headcounts differ?**

The published size range and the employee count shown on LinkedIn are different measures. Neither verifies current payroll. Use the website to distinguish similarly named companies.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Company names or LinkedIn company links |
| **We do** | Read each company's public LinkedIn page |
| **You get** | One row per company: name, industry, size, employee count, followers, headquarters, founded year, specialties, website, description, every office, similar and affiliated pages, cover image and latest post, plus every field the supplier returns (`source_data`) |
| **It costs** | $3 per 1,000 companies + $0.001 per run. A company that cannot be found is not charged. No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to LinkedIn or list employees |
| **What others don't do** | Gives the exact employee count, headquarters, specialties and latest post of a company page, from a link or just a name. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `companies` | array | Company names or LinkedIn company URLs to monitor. Default: `["Stripe", "Notion"]`. |
| `currentProfiles` | array | Skip the chained fetch and pass profile data directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained profile actor", "authorization": "public_`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice. |

## Example output

A row as shown in the Actor's README:

```json
{
  "profile_id": "linkedin:Stripe",
  "platform": "linkedin",
  "username": "(hidden here)",
  "followers": 1784465,
  "posts_count": null,
  "latest_post_id": "7519107159457038336",
  "bio": "Stripe builds programmable financial services. Millions of companies—from the world’s largest enterprises to the most ambitious startups—...",
  "website": "https://stripe.com",
  "companyName": "Stripe",
  "universalName": "stripe",
  "linkedinUrl": "https://www.linkedin.com/company/stripe",
  "tagline": "Help increase the GDP of the internet.",
  "description": "Stripe builds programmable financial services. Millions of companies—from the world’s largest enterprises to the most ambitious startups—...",
  "industry": "Technology, Information and Internet",
  "companySize": "5,001-10,000 employees",
  "employeeCount": 16694,
  "followerCount": 1784465,
  "headquarters": "South San Francisco, California",
  "organizationType": "Privately Held",
  "foundedYear": 2010,
  "logoUrl": "https://media.licdn.com/dms/image/v2/D560BAQE2ZfJyfn-VCg/company-logo_200_200/B56ZlyKwpUKIAI-/0/1758557047806/stripe_logo?e=2147483647&v=...",
  "latestPostId": "7519107159457038336",
  "latestPostText": "Toto Wolff of the Mercedes-AMG PETRONAS Formula One Team joins John Collison to discuss today’s Formula 1, why live sports are immune to...",
  "latestPostDate": "2026-10-22T18:47:25.068Z",
  "latestPostUrl": "https://www.linkedin.com/posts/stripe_toto-wolff-of-the-mercedes-amg-petronas-formula-activity-7519107159457038336-81L5",
  "latestPostLikes": 252,
  "recentPostUrls": [
    "https://www.linkedin.com/posts/stripe_toto-wolff-of-the-mercedes-amg-petronas-formula-activity-7519107159457038336-81L5",
    "https://www.linkedin.com/posts/stripe_new-perks-for-stripe-atlas-founders-supabase-activity-7519068795169071104-fiUp"
  ],
  "city": "South San Francisco",
  "region": "California",
  "country": "US",
  "postalCode": "94080",
  "street": "354 Oyster Point Blvd",
  "dataSource": "linkedin-public-page",
  "searchInput": "Stripe",
  "record_id": "linkedin:Stripe",
  "change_type": "new",
  "why_it_matters": "New since the last check (a first run returns every item as new)."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/linkedin-company-scraper").call(run_input={
    "companies": [
        "Stripe",
        "Notion"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~linkedin-company-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"companies": ["Stripe", "Notion"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/linkedin-company-scraper` as a tool.

Full documentation, pricing and the latest changes: [LinkedIn Company Info Scraper - Employee Count, Size, HQ](https://apify.com/om_kh/linkedin-company-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by linkedinUrl and review employeeCount, companySize, website. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
