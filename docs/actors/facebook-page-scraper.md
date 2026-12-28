---
title: "Facebook Page Info Scraper - Followers, Contact, About"
description: "Facebook page info scraper: any public page's name, category, followers, likes, description, website, phone and address. Monitor mode tracks follower changes, new posts and all-time highs. No login. $1.56/1K pages."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Facebook Page Info Scraper - Followers, Contact, About

Facebook page info scraper: any public page's name, category, followers, likes, description, website, phone and address. Monitor mode tracks follower changes, new posts and all-time highs. No login. $1.56/1K pages.

**Run it on Apify:** [https://apify.com/om_kh/facebook-page-scraper](https://apify.com/om_kh/facebook-page-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Public Facebook page links |
| **We do** | Read each page's public profile, and compare with your last run |
| **You get** | One row per page: name, category, followers, likes, website, phone, creation date, ad status and confirmed owner, plus every field the supplier returns (`source_data`) |
| **It costs** | $1.56 per 1,000 pages + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `apify/facebook-pages-scraper` that this robot runs for you, at its own price (about $12 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Facebook or read private profiles |
| **What others don't do** | Monitor mode reports follower changes, the newest post, and when a page reaches its highest follower count so far, instead of a one-off snapshot. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `pageUrls` | array | Facebook page URLs to monitor for follower/post changes. |
| `currentProfiles` | array | Skip the chained fetch and pass page data directly. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained Facebook pages actor", "authorization": "`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "profile_id": "facebook:nike",
  "platform": "facebook",
  "username": "(hidden here)",
  "followers": 39000000,
  "website": "http://nike.com/",
  "facebookUrl": "https://www.facebook.com/nike",
  "categories": [
    "Page",
    "Sportswear Store"
  ],
  "info": [
    "Nike. 39,497,682 followers",
    "140,661 talking about this"
  ],
  "likes": 0,
  "title": "Nike",
  "pageId": "100044541544829",
  "pageName": "nike",
  "pageUrl": "https://www.facebook.com/nike",
  "websites": [
    "http://nike.com/"
  ],
  "CONFIRMED_OWNER_LABEL": "NIKE, Inc.",
  "phone": "(hidden here)",
  "followings": "(hidden here)",
  "profilePictureUrl": "(hidden here)",
  "coverPhotoUrl": "https://scontent-hou1-1.xx.fbcdn.net/v/t39.30808-6/285211224_10159903868008445_5477337468887983165_n.png?stp=dst-png&cstp=mx851x315&ctp=s...",
  "profilePhoto": "https://www.facebook.com/photo/?fbid=865378788290165&set=a.865378794956831",
  "category": "Sportswear Store",
  "creation_date": "May 21, 2008",
  "ad_status": "This Page is currently running ads.",
  "confirmed_owner": "NIKE, Inc. is responsible for this Page.",
  "facebookId": "100044541544829",
  "record_id": "facebook:nike",
  "change_type": "new",
  "why_it_matters": "New since the last check (a first run returns every item as new)."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/facebook-page-scraper").call(run_input={
    "pageUrls": [
        "https://www.facebook.com/nike",
        "https://www.facebook.com/allbirds"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~facebook-page-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"pageUrls": ["https://www.facebook.com/nike", "https://www.facebook.com/allbirds"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/facebook-page-scraper` as a tool.

Full documentation, pricing and the latest changes: [Facebook Page Info Scraper - Followers, Contact, About](https://apify.com/om_kh/facebook-page-scraper).
