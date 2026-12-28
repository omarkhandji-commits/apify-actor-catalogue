---
title: "Zillow Scraper API - Listings, Zestimate, Price Cuts, ZIP"
description: "Scrape Zillow listings by search URL, ZIP code or city: address, price, beds, baths, area, lot size, status, Zestimate, rent Zestimate, price per sqft, broker. Monitor mode flags new listings, price cuts, sold homes. No login. $0.30/1K listings. All supplier fields included."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Zillow Scraper API - Listings, Zestimate, Price Cuts, ZIP

Scrape Zillow listings by search URL, ZIP code or city: address, price, beds, baths, area, lot size, status, Zestimate, rent Zestimate, price per sqft, broker. Monitor mode flags new listings, price cuts, sold homes. No login. $0.30/1K listings. All supplier fields included.

**Run it on Apify:** [https://apify.com/om_kh/zillow-listings-scraper](https://apify.com/om_kh/zillow-listings-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Zillow search links, ZIP codes or cities |
| **We do** | Read the listings, and compare with your last run |
| **You get** | One row per listing: address, price, beds, baths, area, lot size, status, days on Zillow, Zestimate, rent Zestimate, price per square foot, open house, broker and photos (empty when Zillow does not show them), with new listings and price cuts flagged, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.30 per 1,000 listings + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `deepmine/zillow-scraper` that this robot runs for you, at its own price (about $0.89 per 1,000 results). If it returns nothing, `lergassy/zillow-scraper` is asked instead (about $1.30 per 1,000). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Zillow or contact agents |
| **What others don't do** | Flags new listings, price cuts (with the percentage) and homes going pending or sold, and tells you when a price is the lowest seen for that home. Monitor mode returns only what changed since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `searchUrls` | array | Paste a Zillow search URL (filters and map area included), or simply type a ZIP code (78701) or a city (Austin, TX). |
| `currentProducts` | array | Skip the chained fetch and pass listing data directly. |
| `previousProducts` | array | Prior-run listings; used to compute changes when not in persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained Zillow actor", "authorization": "public_s`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "product_id": "29430368",
  "name": "208 W Garrett Run, Austin, TX 78753",
  "price": 195000.0,
  "currency": "USD",
  "in_stock": true,
  "home_status": "FOR_SALE",
  "source_url": "https://www.zillow.com/homedetails/208-W-Garrett-Run-Austin-TX-78753/29430368_zpid/",
  "source": "zillow",
  "zip_query": "https://www.zillow.com/homes/for_sale/?searchQueryState=...",
  "photo": "https://photos.zillowstatic.com/fp/0c0e314b42d0fa0ff4bc615d28e575f1-p_e.jpg",
  "address": "208 W Garrett Run, Austin, TX 78753",
  "priceUsd": 195000,
  "pricePerSqft": 154,
  "status": "For sale",
  "listingSubType": "For sale by agent",
  "beds": 3,
  "baths": 2,
  "livingArea": 1268,
  "lotSize": 8342,
  "homeType": "Single family",
  "zestimate": 193100,
  "rentZestimate": 1840,
  "daysOnZillow": 0,
  "has3dTour": false,
  "hasVideo": false,
  "brokerName": "All City Real Estate Ltd. Co",
  "photos": [
    "https://photos.zillowstatic.com/fp/0c0e314b42d0fa0ff4bc615d28e575f1-p_e.jpg",
    "https://photos.zillowstatic.com/fp/3c318ec7804cc360f6d4d54712b1577d-p_e.jpg"
  ],
  "photoCount": 27,
  "propertyUrl": "https://www.zillow.com/homedetails/208-W-Garrett-Run-Austin-TX-78753/29430368_zpid/",
  "street": "208 W Garrett Run",
  "city": "Austin",
  "state": "TX",
  "zipcode": "78753",
  "latitude": 30.368814,
  "longitude": -97.68911,
  "zpid": "29430368",
  "scrapedAt": "2026-12-26T08:07:40Z",
  "taxAssessedValue": 290257,
  "addressStreet": "208 W Garrett Run",
  "addressCity": "Austin",
  "addressState": "TX",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/zillow-listings-scraper").call(run_input={
    "searchUrls": [
        "https://www.zillow.com/homes/for_sale/?searchQueryState=%7B%22isMapVisible%22%3Atrue%2C%22mapBounds%22%3A%7B%22west%22%3A-98.0%2C%22east%22%3A-97.5%2C%22south%22%3A30.1%2C%22north%22%3A30.5%7D%2C%22filterState%22%3A%7B%22sort%22%3A%7B%22value%22%3A%22days%22%7D%7D%2C%22isListVisible%22%3Atrue%7D"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~zillow-listings-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchUrls": ["https://www.zillow.com/homes/for_sale/?searchQueryState=%7B%22isMapVisible%22%3Atrue%2C%22mapBounds%22%3A%7B%22west%22%3A-98.0%2C%22east%22%3A-97.5%2C%22south%22%3A30.1%2C%22north%22%3A30.5%7D%2C%22filterState%22%3A%7B%22sort%22%3A%7B%22value%22%3A%22days%22%7D%7D%2C%22isListVisible%22%3Atrue%7D"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/zillow-listings-scraper` as a tool.

Full documentation, pricing and the latest changes: [Zillow Scraper API - Listings, Zestimate, Price Cuts, ZIP](https://apify.com/om_kh/zillow-listings-scraper).
