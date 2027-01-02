---
title: "Google Maps Business Scraper API - Name, Rating, Phone"
description: "Google Maps business scraper API for local leads. Export names, phone numbers, addresses, websites, ratings and place IDs by city and category. Monitor changes. No Google login. $0.92 per 1,000 places + $0.001 per run + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Google Maps Business Scraper API - Name, Rating, Phone

Google Maps business scraper API for local leads. Export names, phone numbers, addresses, websites, ratings and place IDs by city and category. Monitor changes. No Google login. $0.92 per 1,000 places + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/google-maps-business-scraper](https://apify.com/om_kh/google-maps-business-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Build a directory that can be checked by hand

Match a business name to its address and website. A public phone number does not verify who will answer.

**Key results**

**Title** (`title`) · **Address** (`address`) · **Rating** (`rating`) · **Website** (`website`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`imagesCount`, `permanently_closed`, `phone`, `placeId`, `plusCode`, `reviews_count`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `accessibilityOptions_wheelchairAccessibleEntrance`, `accessibilityOptions_wheelchairAccessibleParking`, `accessibilityOptions_wheelchairAccessibleRestroom`, `addressComponents_count`, `addressDescriptor_areas_count`
- `addressDescriptor_areas_name`, `addressDescriptor_landmarks_count`, `addressDescriptor_landmarks_name`, `adrFormatAddress`, `amenities_count`
- `amenities_name`, `area`, `businessStatus`, `businessType`, `categories`
- `change_type`, `cid`, `city`, `countryCode`, `coverPhotoUrl`
- `dataId`, `entranceLatitude`, `entranceLongitude`, `featuredReviews_count`, `featuredReviews_text`
- `formattedAddress`, `googleCategoryId`, `googleMapsLinks_directionsUri`, `googleMapsLinks_photosUri`, `googleMapsLinks_placeUri`
- `googleMapsLinks_reviewsUri`, `googleMapsLinks_writeAReviewUri`, `googleMapsTypeLabel`, `googleMapsUri`, `hoursStatus`
- `hours_count`, `hours_fingerprint`, `iconBackgroundColor`, `iconMaskBaseUri`, `imageCategories`
- `isAdvertisement`, `isClaimed`, `isOpenNow`, `isVerified`, `knowledgeGraphId`
- `latitude`, `longitude`, `meta_scrapedAt`, `ownerId`, `ownerLink`
- `ownerName`, `peopleAlsoSearch_Google_Inc`, `peopleAlsoSearch_Google_REVY`, `peopleAlsoSearch_Google_Sydney_One_Darling_Island`, `peopleAlsoSearch_buy_office_pyrmont`
- `peopleAlsoSearch_count`, `peopleAlsoSearch_title`, `phone2`, `phoneIntl`, `phoneIntl2`
- `photoTier`, `photos_count`, `photos_id`, `photos_url`, `placeTypes`
- `place_id`, `postalCode`, `primaryType`, `primaryTypeDisplayName`, `profileImageUrl`
- `pureServiceAreaBusiness`, `rank`, `regionHierarchy_count`, `reviewCount`, `reviewHighlights`
- `reviewSnippets_count`, `reviewSnippets_text`, `reviewTopics_count`, `reviewsLink`, `reviewsPerRating`
- `reviewsSummary`, `serviceOptions_onsiteServices`, `serviceOptions_restroom`, `serviceOptions_wheelchairAccessibleEntrance`, `serviceOptions_wheelchairAccessibleParking`
- `serviceOptions_wheelchairAccessibleRestroom`, `shortAddress`, `state`, `street`, `streetViewPanoId`
- `streetViewUrl`, `subDestinations_count`, `subDestinations_name`, `temporarily_closed`, `timezone`
- `totalPhotoCount`, `utcOffsetMinutes`, `viewport_high_latitude`, `viewport_high_longitude`, `viewport_low_latitude`
- `viewport_low_longitude`, `websiteDomain`, `why_it_matters`

## Try this example

**[Build a local coffee shop directory](https://apify.com/om_kh/google-maps-business-scraper/examples/vigia-local-business-monitor-quickstart)**

Start with coffee shops in Austin. Deduplicate by place ID, then review listings without a website and verify them on Maps.

**Fields to compare**

`title` · `address` · `website` · `phone` · `placeId`

**Does an empty website field prove the business has no site?**

No. A website may be missing from the listing. Verify before using the directory for market research.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | A search and a place, such as `dentist` in `Montreal` |
| **We do** | Search Google Maps and read each business, and compare with your last run |
| **You get** | Up to 180 places per run with `maxPlaces` (default 10, about 60 per search query, 3 queries). One row per place: name, category, rating, review count, address, phone, website, opening status, coordinates, place ID and link, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.92 per 1,000 places + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `kaix/google-maps-places-scraper` that this robot runs for you, at its own price (about $0.08 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Need a Google API key or sign in to Google |
| **What others don't do** | Monitor mode tells you whether a business is still open or has closed or reopened, how its rating is trending, and when its hours or review pace change, instead of a plain list of places. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `placeUrls` | array | Google Maps URLs for the business(es) or competitors to track. |
| `searchQueries` | array | Alternative to placeUrls: search terms, e.g. "coffee shop" combined with a location. |
| `maxPlaces` | integer | Total places for all search queries together. Default 10, up to 180. |
| `locationQuery` | string | City/region to search in, e.g. "Montreal, Canada". |
| `currentPlaces` | array | Bring your own place records (e.g. from a prior Google Maps scraper run) instead of fetching them. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run's own change events may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Google Maps place data (via kaix/google-maps-p`. |

## Example output

A row as shown in the Actor's README:

```json
{
  "place_id": "ChIJN1t_tDeuEmsRUsoyG83frY4",
  "title": "Google Sydney - Pirrama Road",
  "rating": 4.1,
  "reviews_count": 1220,
  "address": "Ground Floor/48 Pirrama Rd, Pyrmont NSW 2009, Australia",
  "categories": [
    "Corporate office",
    "Software company"
  ],
  "hours_fingerprint": "v2:1d946720afe77823",
  "permanently_closed": false,
  "temporarily_closed": false,
  "formattedAddress": "Ground Floor/48 Pirrama Rd, Pyrmont NSW 2009, Australia",
  "shortAddress": "Google Sydney - Pirrama Road, Ground Floor/48 Pirrama Rd, Pyrmont",
  "street": "Ground Floor/48 Pirrama Rd",
  "city": "Pyrmont",
  "postalCode": "2009",
  "state": "NSW",
  "countryCode": "AU",
  "latitude": -33.866489,
  "longitude": 151.1958561,
  "timezone": "Australia/Sydney",
  "area": "Pyrmont NSW, Australia",
  "entranceLatitude": -33.866489,
  "entranceLongitude": 151.1958561,
  "plusCode": "4RRH45MW+C8",
  "utcOffsetMinutes": 660,
  "adrFormatAddress": "Ground Floor/<span class=\"street-address\">48 Pirrama Rd</span>, <span class=\"locality\">Pyrmont</span> <span class=\"region\">NSW</span> <sp...",
  "placeId": "ChIJN1t_tDeuEmsRUsoyG83frY4",
  "dataId": "0x6b12ae37b47f5b37:0x8eaddfcd1b32ca52",
  "website": "http://google.com/",
  "phone": "(hidden here)",
  "phoneIntl": "(hidden here)",
  "phone2": "(hidden here)",
  "phoneIntl2": "(hidden here)",
  "hoursStatus": "Closed · Opens 8:30 AM Mon",
  "isOpenNow": false,
  "googleMapsUri": "https://www.google.com/maps/place/Google+Sydney+-+Pirrama+Road,+Ground+Floor%2F48+Pirrama+Rd,+Pyrmont+NSW+2009,+Australia/@-33.866489,151...",
  "profileImageUrl": "https://lh6.googleusercontent.com/-G07I17q8WY8/AAAAAAAAAAI/AAAAAAAAAAA/vCgGhXTAdKc/s44-p-k-no-ns-nd/photo.jpg",
  "ownerId": "(hidden here)",
  "cid": "10281119596374313554",
  "knowledgeGraphId": "/g/1td76qvq",
  "businessType": "corporate_office",
  "primaryType": "corporate_office",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/google-maps-business-scraper").call(run_input={
    "placeUrls": [
        "https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~google-maps-business-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"placeUrls": ["https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/google-maps-business-scraper` as a tool.

Full documentation, pricing and the latest changes: [Google Maps Business Scraper API - Name, Rating, Phone](https://apify.com/om_kh/google-maps-business-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by placeId and review website, address. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
