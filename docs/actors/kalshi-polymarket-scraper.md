---
title: "Polymarket & Kalshi API - Prediction Market Odds"
description: "Get Kalshi and Polymarket odds together in one table. Search any topic and compare implied probability, yes price, bid/ask, spread and volume. Also 24h move, liquidity, open interest, close time and rules. Open or resolved markets, optional live order book and AI reading. $3 per 1,000 markets."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Polymarket & Kalshi API - Prediction Market Odds

Get Kalshi and Polymarket odds together in one table. Search any topic and compare implied probability, yes price, bid/ask, spread and volume. Also 24h move, liquidity, open interest, close time and rules. Open or resolved markets, optional live order book and AI reading. $3 per 1,000 markets.

**Run it on Apify:** [https://apify.com/om_kh/kalshi-polymarket-scraper](https://apify.com/om_kh/kalshi-polymarket-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## How the allowance works

With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 20 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Topics (elections, the Fed, crypto, sports...), Kalshi tickers (`KXFED`), or nothing, for what trades most right now |
| **We do** | Read Kalshi and Polymarket |
| **You get** | One row per market: implied probability, yes price, bid / ask, spread, 24-hour move, volume, liquidity, open interest, close time, resolution rules, No price, resolved outcome, resolution source, event and token IDs, bid / ask size; options: live order book, daily price history up to 30 days, the same market on the other exchange with the price gap |
| **It costs** | $3 per 1,000 markets + $0.001 per run. For 30 daily runs of 200 markets, 180 rows per run are billed. At base prices the total is **$16.23** including run fees, before optional extras. Up to 20 results per run are exempt from this Actor’s result fee, capped at half the results rounded down. With three results, one is free and two are billed. Run fees still apply. No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Place trades or give financial advice |
| **What others don't do** | Polymarket and Kalshi in one table, with a live order book on request, and a view of the same bet priced on both sites. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `searchTerms` | array | Topics to search on both exchanges, one per line (up to 20), e.g. 'fed rate', 'bitcoin', 'election'. Default: `["fed rate", "bitcoin"]`. |
| `platforms` | array | Kalshi, Polymarket or both (default). Default: `["kalshi", "polymarket"]`. |
| `status` | string | Open markets (default), resolved ones for back-testing, or both. Default: `"active"`. |
| `maxMarkets` | integer | 1 to 1,000. Default: `100`. |
| `category` | string | Optional: Economics, Politics, Elections, Crypto, Sports, Entertainment, Climate and Weather, Science and Technology, Financials or Companies. |
| `minVolume` | number | Optional: skip markets with less total traded volume (Kalshi contracts / Polymarket USD). Default: `1000`. |
| `sortBy` | string | 24h volume (default), total volume, liquidity or closing soonest. Default: `"volume24h"`. |
| `includeOrderbook` | boolean | Add an orderbook object to each market (YES side): the best bids and asks with their size, read live from Kalshi and the Polymarket CLOB. Default: `false`. |
| `orderbookDepth` | integer | How many price levels per side (1 to 50). Default: `10`. |
| `historyDays` | integer | 0 = off. 1 to 30: add the daily price of each market over that many days (priceHistory: date, price, volume) and its change over the period (priceChangeOverPeriod), from Kalshi's and Polymarket's official APIs. Default: `0`. |
| `compareAcrossPlatforms` | boolean | For each market, the closest market on the other exchange in the same run (crossPlatformMatch: question, yes price, similarity, priceGapPct). Default: `false`. |
| `compareMinScore` | number | Share of shared words needed to call two questions the same market (0.2 to 1). Default: `0.5`. |
| `analyzeWithAi` | boolean | Add an ai object to each market: what it asks, what settles it, key factors and ambiguities in its rules. Default: `false`. |
| `anthropicApiKey` | string | Needed only for the AI analysis. |
| `aiModel` | string | Claude model ID, e.g. claude-opus-5-5 (default), claude-sonnet-5-5 or claude-haiku-4-5 for a lower cost. Default: `"claude-opus-5-5"`. |
| `maxAiRows` | integer | The AI reads at most this many results per run (1 to 500), to keep your model bill predictable. Default: `100`. |
| `maxTotalChargeUsd` | number | Optional hard cost cap for this run. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "platform": "polymarket",
  "marketId": "0x12aa13b3da17ceae1b0a59b5d5b77121e91bb79b4bb0b52bf6543ed3f8d0953b",
  "question": "Will the Fed increase interest rates by 25 bps after the October 2026 meeting?",
  "eventTitle": "Fed Decision in October?",
  "outcome": "Yes",
  "yesPrice": 0.065,
  "impliedProbabilityPct": 6.5,
  "bestBid": 0.06,
  "bestAsk": 0.07,
  "spread": 0.01,
  "lastPrice": 0.07,
  "change24h": 0.01,
  "volume": 13904629.528330002,
  "volume24h": 1236896.6302630003,
  "liquidity": 616736.2329,
  "outcomes": [
    {
      "name": "(hidden here)",
      "price": 0.065
    },
    {
      "name": "(hidden here)",
      "price": 0.935
    }
  ],
  "category": "Fed, fomc, Trump",
  "closeTime": "2026-10-29T03:59:00Z",
  "marketStatus": "active",
  "rules": "The FED interest rates are defined in this market by the upper bound of the target federal funds range. The decisions on the target feder...",
  "url": "https://polymarket.com/event/fed-decision-in-october-20260617190323537",
  "searchQuery": "fed rate"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/kalshi-polymarket-scraper").call(run_input={
    "searchTerms": [
        "fed rate",
        "bitcoin"
    ],
    "maxMarkets": 20,
    "minVolume": 1000
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~kalshi-polymarket-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms": ["fed rate", "bitcoin"], "maxMarkets": 20, "minVolume": 1000}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/kalshi-polymarket-scraper` as a tool.

Full documentation, pricing and the latest changes: [Polymarket & Kalshi API - Prediction Market Odds](https://apify.com/om_kh/kalshi-polymarket-scraper).
