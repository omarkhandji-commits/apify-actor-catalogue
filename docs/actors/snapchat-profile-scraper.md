---
title: "Snapchat Profile Scraper - Subscribers, Bio, Spotlight"
description: "Scrape public Snapchat profiles: name, subscribers, bio, website, bio emails, verified badge and related accounts. Public story snaps, highlights, Spotlight views, and optionally every Spotlight video with views, likes and date. No login. $1.50 per 1,000 profiles + supplier."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Snapchat Profile Scraper - Subscribers, Bio, Spotlight

Scrape public Snapchat profiles: name, subscribers, bio, website, bio emails, verified badge and related accounts. Public story snaps, highlights, Spotlight views, and optionally every Spotlight video with views, likes and date. No login. $1.50 per 1,000 profiles + supplier.

**Run it on Apify:** [https://apify.com/om_kh/snapchat-profile-scraper](https://apify.com/om_kh/snapchat-profile-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## In short

| | |
|---|---|
| **You give** | Snapchat usernames |
| **We do** | Read each public profile |
| **You get** | One row per profile: display name, subscribers, bio, website, emails written in the bio, verified badge, story, highlights, lenses, related accounts and Spotlight views; option: every Spotlight video with its link, views, likes, shares, number of comments and date. An account without a public profile gets a clear, free row |
| **It costs** | $1.50 per 1,000 profiles, + $0.001 per Spotlight video if you ask for them, + $0.001 per run. A username that does not exist, or a private account, is never charged by this Actor. Apify also bills the supplier Actor `automation-lab/snapchat-scraper` that reads Snapchat for you, at its own price: $0.005 per run + about $1.70 per 1,000 profiles, Spotlight videos included. Example: 100 profiles = about $0.33 in total. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Read private personal accounts or sign in to Snapchat |
| **What others don't do** | Reads public profiles with Spotlight views, story snaps and highlights, and can list every Spotlight video with views, date and hashtags. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `profiles` | array | Snapchat usernames or profile links (snapchat.com/add/...), one per line (up to 1,000). Default: `["kyliejenner", "https://www.snapchat.com/add/mrbeast"]`. |
| `includeSpotlightVideos` | boolean | Also return one row per public Spotlight video (views, likes, shares, upload date, thumbnail, video link). +$0.001 per video. Default: `false`. |
| `includeStories` | boolean | Add to each profile its public story snaps with media links, and its highlights (title, cover, number of snaps). Default: `true`. |
| `maxTotalChargeUsd` | number | Optional hard cost cap for this run. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "type": "profile",
  "username": "(hidden here)",
  "displayName": "(hidden here)",
  "profileUrl": "https://www.snapchat.com/add/kyliejenner",
  "subscribers": 28270300,
  "website": "https://kyliecosmetics.com/",
  "isVerified": true,
  "createdAt": "2019-05-22T18:01:50.393Z",
  "lastUpdatedAt": "2026-11-11T18:46:02.778Z",
  "heroImageUrl": "https://cf-st.sc-cdn.net/aps/bolt/aHR0cHM6Ly9jZi1zdC5zYy1jZG...",
  "isBusinessProfile": true,
  "profilePictureUrl": "https://cf-st.sc-cdn.net/aps/bolt/aHR0cHM6Ly9jZi1zdC5zYy1jZG...",
  "snapcodeUrl": "https://gcp.api.snapchat.com/web/deeplink/snapcode?username=...",
  "hasPublicStory": true,
  "publicStorySnaps": 102,
  "curatedHighlights": 32,
  "storySnaps": [
    {
      "index": 0,
      "mediaType": "image",
      "mediaUrl": "https://cf-st.sc-cdn.net/d/5CCrSpYfaHlooxlvMsPdq.1023.IRZXSO..."
    },
    {
      "index": 1,
      "mediaType": "image",
      "mediaUrl": "https://cf-st.sc-cdn.net/d/ayiv1imwPB4dFoZeCAwuM.1023.IRZXSO..."
    }
  ],
  "highlights": [
    {
      "title": "my morning <3",
      "thumbnailUrl": "https://cf-st.sc-cdn.net/d/2c69RsW8eVxCmzNW3mvYh.410?mo=Gjca...",
      "snapCount": 7
    },
    {
      "title": "summer ☀️",
      "thumbnailUrl": "https://cf-st.sc-cdn.net/d/8GPPhGGZ3UdpHSukk2ytV.410?mo=Gjca...",
      "snapCount": 56
    }
  ],
  "spotlightVideos": 11,
  "spotlightTotalViews": 3230682,
  "spotlightTotalLikes": 93420,
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/snapchat-profile-scraper").call(run_input={
    "profiles": [
        "kyliejenner",
        "https://www.snapchat.com/add/mrbeast"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~snapchat-profile-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"profiles": ["kyliejenner", "https://www.snapchat.com/add/mrbeast"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/snapchat-profile-scraper` as a tool.

Full documentation, pricing and the latest changes: [Snapchat Profile Scraper - Subscribers, Bio, Spotlight](https://apify.com/om_kh/snapchat-profile-scraper).
