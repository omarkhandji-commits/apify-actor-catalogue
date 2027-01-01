---
title: "Instagram Lookalike Scraper - Similar Accounts & Followers"
description: "Find Instagram lookalikes for influencer campaigns. Compare similar profiles by category, followers and available engagement. Check profile links and public bios before shortlisting creators. $0.007 per profile + $0.0008 per recent post + $0.001 per run. Supplier fees apply."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Instagram Lookalike Scraper - Similar Accounts & Followers

Find Instagram lookalikes for influencer campaigns. Compare similar profiles by category, followers and available engagement. Check profile links and public bios before shortlisting creators. $0.007 per profile + $0.0008 per recent post + $0.001 per run. Supplier fees apply.

**Run it on Apify:** [https://apify.com/om_kh/instagram-profile-lookalike-scraper](https://apify.com/om_kh/instagram-profile-lookalike-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Shortlist similar public creator accounts

Use profile links and compare audience size and engagement. Similarity is a starting point for manual review.

**Key results**

**Username** (`username`) · **Followers** (`followers`) · **Engagement** (`engagement_rate`) · **URL** (`profile_url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`is_business`, `avg_comments_recent`, `bio`, `evidence`, `external_url`, `external_urls`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `following`, `full_name`, `instagram_id`, `is_private`, `last_post_at`
- `median_recent_likes`, `posts_count`, `profile_pic_url`, `verified`

## Try this example

**[Find similar Instagram creators from one seed](https://apify.com/om_kh/instagram-profile-lookalike-scraper/examples/find-similar-instagram-profiles)**

Start with natgeo and one level of discovery. Remove the seed and duplicate profile URLs before checking potential collaborators.

**Fields to compare**

`username` · `followers` · `category` · `engagement_rate` · `profile_url`

**Does a recommendation prove audience overlap?**

No. Related profiles are candidates. Open their recent content to check the subject and audience before adding them to a shortlist.

## In short

| | |
|---|---|
| **You give** | One Instagram profile |
| **We do** | Find accounts similar to it and measure each one |
| **You get** | One row per similar account: followers, following, posts, business flag, verified badge, category, bio, e-mails and social links written in the bio, every bio link, profile photo, website, engagement rate, median recent likes and last post date, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.007 per profile + $0.0008 per recent post + $0.001 per run. Apify also bills the two supplier Actors this robot runs for you: `apify/instagram-scraper` (about $2.70 per 1,000 profiles) and, to find the similar accounts, `deepmine/instagram-similar-accounts` (about $0.39 per 1,000), at their own prices. An item that returns an error is never charged. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Instagram or read private accounts |
| **What others don't do** | Each similar account comes with followers, engagement rate, bio contact and verification level, not just a username. Monitor mode returns only new lookalikes. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `seedForLookalike` | string | One Instagram username. Default: `"natgeo"`. |
| `maxResults` | integer | The most profiles this run returns, all included. Default: `25`. |
| `usernames` | array | Instagram usernames or full profile URLs to read as they are, without looking for similar accounts. |
| `profileUrls` | array | Full Instagram profile URLs, if you have them instead of bare usernames. |
| `lookalikeDepth` | integer | How many levels of similar accounts to expand from the seed. Default: `1`. |
| `includeRecentPosts` | boolean | Attach each profile's recent posts (likes, comments, date). Default: `false`. |
| `recentPostsCount` | integer | How many recent posts to attach per profile, when enabled. Default: `12`. |
| `monitorEnabled` | boolean | On later runs with the same Monitor ID, deliver only profiles not seen before. Default: `false`. |
| `monitorId` | string | Groups runs into one monitored target. |
| `maxTotalChargeUsd` | number | Hard ceiling on what this run can bill you. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "username": "(hidden here)",
  "profile_url": "https://www.instagram.com/nasa",
  "full_name": "(hidden here)",
  "followers": 104360501,
  "following": "(hidden here)",
  "posts_count": 4974,
  "is_business": true,
  "category": "Government Agencies",
  "bio": "Making the seemingly impossible, possible. ✨",
  "external_url": "https://www.nasa.gov/",
  "engagement_rate": 0.0022,
  "median_recent_likes": 227624,
  "last_post_at": "2026-10-10T15:15:02.000Z",
  "lookalikes": [
    {
      "username": "(hidden here)",
      "full_name": "(hidden here)",
      "is_verified": true
    },
    {
      "username": "(hidden here)",
      "full_name": "(hidden here)",
      "is_verified": true
    }
  ]
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/instagram-profile-lookalike-scraper").call(run_input={
    "seedForLookalike": "natgeo",
    "maxResults": 10
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~instagram-profile-lookalike-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"seedForLookalike": "natgeo", "maxResults": 10}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/instagram-profile-lookalike-scraper` as a tool.

Full documentation, pricing and the latest changes: [Instagram Lookalike Scraper - Similar Accounts & Followers](https://apify.com/om_kh/instagram-profile-lookalike-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by username and review followers, engagement_rate. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.

A seed can return just its own profile. An empty lookalikes array means the suggestion source returned no accounts. A missing field can mean the source failed or the limit left no room for suggestions. In batch monitoring, only delivered profiles are remembered and only delivered chargeable profiles count toward recent-post fees.
