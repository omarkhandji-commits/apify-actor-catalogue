---
title: "Instagram Profile Posts Scraper - Reels, Captions, Views"
description: "Compare recent Instagram Reels and posts from public profiles. Export captions, links and dates with each result. Check comments, video views and duration when available. No Instagram login. $1 per 1,000 posts + $0.001 per run + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Instagram Profile Posts Scraper - Reels, Captions, Views

Compare recent Instagram Reels and posts from public profiles. Export captions, links and dates with each result. Check comments, video views and duration when available. No Instagram login. $1 per 1,000 posts + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/instagram-profile-scraper](https://apify.com/om_kh/instagram-profile-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Compare reels and regular posts

Group by format before comparing interactions. A missing view count is not proof that a video had no views.

**Key results**

**Published** (`published_at`) · **Row type** (`type`) · **Comments count** (`commentsCount`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`displayUrl`, `isPinned`, `paidPartnership`, `productType`, `text`, `videoDuration`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `videoPlayCount`, `mentions`, `alt`, `author`, `dimensionsHeight`
- `dimensionsWidth`, `firstComment`, `isCommentsDisabled`, `latestComments_count`, `latestComments_ownerUsername`
- `latestComments_text`, `ownerFullName`, `ownerId`, `profile_accountType`, `profile_biography`
- `profile_engagement_activeLast30Days`, `profile_engagement_avgComments`, `profile_engagement_avgLikes`, `profile_engagement_engagementRate`, `profile_engagement_lastPostAt`
- `profile_engagement_medianLikes`, `profile_engagement_postsPerWeek`, `profile_externalUrl`, `profile_followersCount`, `profile_followsCount`
- `profile_fullName`, `profile_highlightReelCount`, `profile_isBusinessAccount`, `profile_postsCount`, `profile_private`
- `profile_profilePicUrlHD`, `profile_signals_followerTier`, `profile_signals_hasContactInfo`, `profile_verified`, `score`
- `shortCode`, `title`, `coauthorProducers_count`, `coauthorProducers_full_name`, `coauthorProducers_username`
- `taggedUsers_full_name`, `taggedUsers_username`, `childPosts_count`, `childPosts_ownerUsername`, `childPosts_url`
- `audioUrl`, `musicInfo_audio_id`, `musicInfo_should_mute_audio`, `musicInfo_song_name`, `musicInfo_uses_original_audio`
- `originalHeight`, `originalWidth`, `videoUrl`, `taggedUsers_count`

## Try this example

**[Audit a public Instagram content calendar](https://apify.com/om_kh/instagram-profile-scraper/examples/vigia-instagram-profile-monitor-quickstart)**

Use Nike as the starting profile. Separate Reels from still images and compare comments across posts of similar age.

**Fields to compare**

`published_at` · `type` · `videoViewCount` · `commentsCount` · `url`

**Should I treat missing video views as zero?**

No. Some post types have no video metric. Compare equivalent formats and keep missing values separate.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Instagram usernames or profile links |
| **We do** | Read the latest posts and reels of each public profile |
| **You get** | One row per post: caption, link, comments, video views and length, music, mentions, place, type and date, plus every field the supplier returns (`source_data`) |
| **It costs** | $1 per 1,000 posts + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `apify/instagram-scraper` that this robot runs for you, at its own price (about $2.70 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in, use your account, or read private content |
| **What others don't do** | Every post row also carries the account card: followers, engagement rate, posting pace and last post date, so one run gives both the posts and the profile. Monitor mode returns only new posts. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `profileUrls` | array | Instagram usernames or profile links, for example natgeo or https://www.instagram.com/natgeo/. |
| `maxResults` | integer | How many results to read for each profile: 1 to 300. Default: `15`. |
| `onlyPostsNewerThan` | string | A date like 2026-01-01, or a period like 2 weeks or 3 months. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "profile_fullName": "(hidden here)",
  "profile_biography": "Just Do It.",
  "profile_externalUrl": "http://empli.fi/nike",
  "profile_followersCount": 290896326,
  "profile_followsCount": 266,
  "profile_postsCount": 1675,
  "profile_verified": true,
  "profile_private": false,
  "profile_isBusinessAccount": true,
  "profile_accountType": "business",
  "profile_businessAddress": {
    "streetAddress": "One Bowerman Dr",
    "cityName": "Beaverton, Oregon",
    "zipCode": "97005",
    "latitude": 45.5076448,
    "longitude": -122.8269159
  },
  "profile_profilePicUrlHD": "(hidden here)",
  "profile_highlightReelCount": 5,
  "profile_joinedRecently": false,
  "profile_engagement_engagementRate": 0.1349,
  "profile_engagement_avgLikes": 389964.42,
  "profile_engagement_medianLikes": 75773,
  "profile_engagement_avgComments": 2496.25,
  "profile_engagement_postsPerWeek": 2.21,
  "profile_engagement_lastPostAt": "2026-10-23T14:00:42.000Z",
  "profile_engagement_activeLast30Days": true,
  "profile_signals_followerTier": "celebrity",
  "profile_signals_hasContactInfo": false,
  "record_id": "4008651950882420385",
  "query_id": "https://www.instagram.com/nike/",
  "title": "Not everyone fits in.\n\nRaffle opens tomorrow at 7AM PST.\n\nhttps://yachty.shop\n\ndir. by me and @camhicks_",
  "url": "https://www.instagram.com/p/Dehl7Xohfah/",
  "text": "Not everyone fits in.\n\nRaffle opens tomorrow at 7AM PST.\n\nhttps://yachty.shop\n\ndir. by me and @camhicks_",
  "author": "(hidden here)",
  "published_at": "2026-10-15T18:30:48.000Z",
  "score": 192726,
  "type": "Video",
  "shortCode": "Dehl7Xohfah",
  "mentions": "(hidden here)",
  "commentsCount": 898,
  "firstComment": "These joints is fire 🔥🔥🔥🔥",
  "dimensionsHeight": 2144,
  "dimensionsWidth": 1206,
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/instagram-profile-scraper").call(run_input={
    "profileUrls": [
        "https://www.instagram.com/nike/"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~instagram-profile-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"profileUrls": ["https://www.instagram.com/nike/"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/instagram-profile-scraper` as a tool.

Full documentation, pricing and the latest changes: [Instagram Profile Posts Scraper - Reels, Captions, Views](https://apify.com/om_kh/instagram-profile-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review commentsCount. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
