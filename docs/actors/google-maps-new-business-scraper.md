---
title: "New Business Leads - New Google Maps Listings by City"
description: "Find local leads in repeated Google Maps searches by city and category. Track names, addresses and ratings by place ID. Newly seen does not mean newly opened. $3 per 1,000 new businesses + $0.001 per run, no supplier fee. Monitoring adds $0.01 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# New Business Leads - New Google Maps Listings by City

Find local leads in repeated Google Maps searches by city and category. Track names, addresses and ratings by place ID. Newly seen does not mean newly opened. $3 per 1,000 new businesses + $0.001 per run, no supplier fee. Monitoring adds $0.01 per check.

**Run it on Apify:** [https://apify.com/om_kh/google-maps-new-business-scraper](https://apify.com/om_kh/google-maps-new-business-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Check newly discovered local businesses

Open the Maps link and compare against your earlier list. First discovery does not establish an opening date.

**Key results**

**Business** (`business_name`) · **Address** (`address`) · **Google Maps** (`google_maps_url`) · **Website** (`website`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`category`, `rating`, `review_count`, `phone`, `categories`, `categoryName`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search may omit them.

- `address`, `amenities_count`, `amenities_name`, `area`, `businessStatus`
- `business_name`, `categories`, `category`, `cid`, `city`
- `claimThisBusiness`, `country`, `countryCode`, `dataId`, `description`
- `formattedAddress`, `googleMapsUri`, `google_maps_url`, `hoursStatus`, `hours_count`
- `knowledgeGraphId`, `latitude`, `longitude`, `neighborhood`, `ownerId`
- `permanentlyClosed`, `phone`, `phoneIntl`, `placeId`, `place_id`
- `postalCode`, `profileImageUrl`, `query_id`, `rank`, `rating`
- `record_id`, `reviewCount`, `review_count`, `reviewsLink`, `state`
- `street`, `temporarilyClosed`, `timezone`, `title`, `website`
- `websiteDomain`

## Try this example

**[Find businesses newly seen in your city search](https://apify.com/om_kh/google-maps-new-business-scraper/examples/vigia-maps-new-business-monitor-quickstart)**

Run the Austin coffee shop search once to establish coverage. Repeat the same area and category to review newly seen place IDs.

**Fields to compare**

`business_name` · `category` · `address` · `review_count` · `google_maps_url`

**Is a newly seen business a confirmed grand opening?**

No. A business may have been missing from a previous search. Check the listing before assigning an opening date.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start and monitoring fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | A city and a business category |
| **We do** | Search Google Maps and compare with your previous check |
| **You get** | One row per business newly listed since your last check: name, category, address, phone, website, rating, review count, coordinates and link |
| **It costs** | $3 per 1,000 new businesses + $0.001 per run. Optional scheduled monitoring: +$0.01 per check (one-off runs never pay it). No supplier fee: this robot reads Google Maps itself. Up to 10 results per run are exempt from the result fee (at most half, rounded down). |
| **What others don't do** | Remembers every Google Maps listing it has already shown you (matched by Google place ID) and returns only the ones that are new since your last check. The first monitored run is a free baseline. |
| **It does not** | Prove a business just opened: "new" means it was not in the results at your previous check |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `searches` | array | A category and area to watch on Google Maps, e.g. 'coffee shops in Austin, TX'. |
| `maxPlacesPerSearch` | integer | Upper bound on how many listings are read per search per run. Default: `10`. |
| `currentItems` | array | Skip the Google Maps search and pass records directly (no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Public Google Maps lists, read by this Actor", "a`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline of everything currently found (no alerts yet). Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate searches never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "ChIJG-gJw2vKRIYROWi2uwOp8QE",
  "query_id": "coffee shops in Austin, TX",
  "place_id": "ChIJG-gJw2vKRIYROWi2uwOp8QE",
  "business_name": "Epoch Coffee",
  "category": "Coffee shop",
  "categories": [
    "Coffee shop"
  ],
  "address": "221 W N Loop Blvd, Austin, TX 78751",
  "city": "Austin",
  "state": "Texas",
  "country": "US",
  "latitude": 30.32,
  "longitude": -97.72,
  "rating": 4.5,
  "review_count": 2557,
  "phone": "(hidden here)",
  "website": "http://www.epochcoffee.com/",
  "google_maps_url": "https://www.google.com/maps/search/?api=1&query=Epoch%20Coffee&query_place_id=ChIJG-gJw2vKRIYROWi2uwOp8QE",
  "placeId": "ChIJG-gJw2vKRIYROWi2uwOp8QE",
  "dataId": "0x8644ca6bc309e81b:0x1f1a903bbb66839",
  "cid": "140078896924485689",
  "knowledgeGraphId": "/g/1v76_180",
  "title": "Epoch Coffee",
  "reviewCount": 2557,
  "reviewsLink": "https://search.google.com/local/reviews?placeid=ChIJG-gJw2vKRIYROWi2uwOp8QE&q=coffee+shops+in+Austin,+TX&hl=en&gl=US",
  "formattedAddress": "221 W N Loop Blvd, Austin, TX 78751",
  "street": "221 W N Loop Blvd",
  "postalCode": "78751",
  "countryCode": "US",
  "neighborhood": "North Loop",
  "area": "Austin, TX",
  "timezone": "America/Chicago",
  "phoneIntl": "(hidden here)",
  "websiteDomain": "epochcoffee.com",
  "description": "Cool, vibrant small-chain cafe featuring nibbles, tea & carefully brewed espresso drinks.",
  "hoursStatus": "Open · Closes 12 AM",
  "businessStatus": "OPERATIONAL",
  "permanentlyClosed": false,
  "temporarilyClosed": false,
  "claimThisBusiness": false,
  "ownerId": "(hidden here)",
  "profileImageUrl": "https://lh5.googleusercontent.com/-WzsTjK0vgDQ/AAAAAAAAAAI/AAAAAAAAAAA/uanMPnqDLak/s44-p-k-no-ns-nd/photo.jpg",
  "googleMapsUri": "https://www.google.com/maps/search/?api=1&query=Epoch%20Coffee&query_place_id=ChIJG-gJw2vKRIYROWi2uwOp8QE",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/google-maps-new-business-scraper").call(run_input={
    "searches": [
        "coffee shops in Austin, TX"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~google-maps-new-business-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searches": ["coffee shops in Austin, TX"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/google-maps-new-business-scraper` as a tool.

Full documentation, pricing and the latest changes: [New Business Leads - New Google Maps Listings by City](https://apify.com/om_kh/google-maps-new-business-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by google_maps_url and review website, address. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
