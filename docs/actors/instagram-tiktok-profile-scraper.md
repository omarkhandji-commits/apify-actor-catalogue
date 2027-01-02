---
title: "Instagram & TikTok Profile Scraper - Followers, Bio"
description: "Track Instagram, TikTok and YouTube profiles in one table. Compare follower growth across runs by platform and username. Monitor bio changes and public links. $2.16 per 1,000 profiles + $0.001 per run. Supplier fee on Instagram only. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Instagram & TikTok Profile Scraper - Followers, Bio

Track Instagram, TikTok and YouTube profiles in one table. Compare follower growth across runs by platform and username. Monitor bio changes and public links. $2.16 per 1,000 profiles + $0.001 per run. Supplier fee on Instagram only. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/instagram-tiktok-profile-scraper](https://apify.com/om_kh/instagram-tiktok-profile-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Compare Instagram and TikTok profiles

Keep platform and username together. Follower counts do not establish the same audience across platforms.

**Key results**

**Platform** (`platform`) · **Username** (`username`) · **Followers** (`followers`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`biography`, `externalUrl`, `followsCount`, `fullName`, `isBusinessAccount`, `posts_count`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `profilePicUrlHD`, `verified`, `accountAbout_available`, `accountType`, `bio`
- `change_type`, `charged`, `contactDetailsChecked`, `dataSource`, `engagement_activeLast30Days`
- `engagement_avgCaptionLength`, `engagement_avgComments`, `engagement_avgLikes`, `engagement_daysSinceLastPost`, `engagement_engagementPerPost`
- `engagement_engagementRate`, `engagement_lastPostAt`, `engagement_medianComments`, `engagement_medianLikes`, `engagement_postsAnalysed`
- `engagement_postsPerWeek`, `engagement_topPost_commentsCount`, `engagement_topPost_likesCount`, `engagement_topPost_shortCode`, `engagement_topPost_timestamp`
- `engagement_topPost_url`, `engagement_videoSharePct`, `externalUrls_count`, `externalUrls_url`, `fbid`
- `followersCount`, `highlightReelCount`, `id`, `inputUrl`, `isProfessionalAccount`
- `latestPosts_count`, `latestPosts_ownerUsername`, `latestPosts_url`, `latest_post_id`, `limitedData`
- `ok`, `postsCount`, `private`, `profilePicUrl`, `profile_id`
- `recordType`, `scrapedAt`, `signals_bioLength`, `signals_contactEmailCount`, `signals_contactPhoneCount`
- `signals_externalLinkCount`, `signals_followerTier`, `signals_followerToFollowingRatio`, `signals_followsPerPost`, `signals_hasBioLink`
- `signals_hasContactInfo`, `videoStats_daysSinceLastVideo`, `videoStats_recentVideos`, `videoStats_videosWithViews`, `why_it_matters`
- `engagement_topHashtags_count`, `engagement_topMentions_count`, `externalUrls_title`, `relatedProfiles_count`, `relatedProfiles_id`
- `relatedProfiles_username`

## Try this example

**[Compare public profiles across social networks](https://apify.com/om_kh/instagram-tiktok-profile-scraper/examples/vigia-social-growth-delta-quickstart)**

Start with Nike on Instagram. Add another supported account and save a second export later to compare the same profile over time.

**Fields to compare**

`platform` · `username` · `followers` · `biography` · `url`

**Can I add follower counts to get unique reach?**

No. Followers can overlap between platforms. Keep the platform and username together and compare each account against its own baseline.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Instagram, TikTok or YouTube usernames, or profile links |
| **We do** | Read each public profile, and compare with your last run |
| **You get** | One row per profile: username, name, followers, following, posts, bio, website, verified flag (business flag on Instagram and TikTok), plus every field the source returns (`source_data`). TikTok and YouTube rows add the newest post: title, views, date, link |
| **It costs** | $2.16 per 1,000 profiles + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). **TikTok and YouTube: no supplier fee**, this robot reads them itself. Instagram: Apify also bills the supplier Actor `dami_studio/instagram-profile-scraper` that this robot runs for you, at its own price (about $0.70 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Read private accounts. Follower history builds up only if you run it on a schedule |
| **What others don't do** | Instagram, TikTok and YouTube profiles in one table with one schema. Monitor mode tracks follower changes, new posts and all-time highs between runs. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `instagramUsernames` | array | Instagram usernames or profile URLs to track. |
| `tiktokUsernames` | array | TikTok usernames or profile URLs to track. |
| `youtubeUsernames` | array | YouTube channel handles (without @) or URLs to track. |
| `currentProfiles` | array | Bring your own normalized profile records instead of fetching them. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run's own change events may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Instagram profile data (via dami_studio/instagr`. |

## Example output

A row as shown in the Actor's README:

```json
{
  "profile_id": "instagram:nike",
  "platform": "instagram",
  "username": "(hidden here)",
  "followers": 290908835,
  "posts_count": 1675,
  "latest_post_id": "4014317612986615579",
  "bio": "Just Do It.",
  "recordType": "profile",
  "inputUrl": "https://www.instagram.com/nike/",
  "id": "13460080",
  "url": "https://www.instagram.com/nike/",
  "fullName": "(hidden here)",
  "biography": "Just Do It.",
  "externalUrl": "http://empli.fi/nike",
  "followersCount": 290908835,
  "followsCount": 266,
  "postsCount": 1675,
  "verified": true,
  "private": false,
  "isBusinessAccount": true,
  "isProfessionalAccount": true,
  "profilePicUrl": "(hidden here)",
  "profilePicUrlHD": "(hidden here)",
  "highlightReelCount": 5,
  "igtvVideoCount": 20,
  "hasChannel": false,
  "joinedRecently": false,
  "fbid": "17841400602400210",
  "dataSource": "profile-api",
  "limitedData": false,
  "scrapedAt": "2026-10-25T03:16:12.671Z",
  "accountType": "business",
  "businessAddress_streetAddress": "One Bowerman Dr",
  "businessAddress_cityName": "Beaverton, Oregon",
  "businessAddress_zipCode": "97005",
  "businessAddress_latitude": 45.5076448,
  "businessAddress_longitude": -122.8269159,
  "accountAbout_available": false,
  "engagement_postsAnalysed": 12,
  "engagement_avgLikes": 387426.92,
  "engagement_medianLikes": 75729.5,
  "engagement_avgComments": 2468.42,
  "engagement_medianComments": 1285.5,
  "engagement_engagementRate": 0.134,
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/instagram-tiktok-profile-scraper").call(run_input={
    "instagramUsernames": [
        "nike",
        "natgeo"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~instagram-tiktok-profile-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"instagramUsernames": ["nike", "natgeo"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/instagram-tiktok-profile-scraper` as a tool.

Full documentation, pricing and the latest changes: [Instagram & TikTok Profile Scraper - Followers, Bio](https://apify.com/om_kh/instagram-tiktok-profile-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by platform, username and review followers, externalUrl. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
