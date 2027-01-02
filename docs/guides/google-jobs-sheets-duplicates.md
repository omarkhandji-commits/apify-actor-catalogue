---
layout: exercise
lang: en
alternate: /guides/offres-emploi-google-sheets.html
other_lang: fr
title: "How to count unique Google Jobs links in Google Sheets"
description: "Find repeated Google Jobs application links, separate missing URLs and test a Google Sheets formula on a four-row CSV before scheduling n8n."
---

[SilentCoreTech](https://silentcoretech.com/products/data-robots/) · [Guides](index.md)

# How to count unique Google Jobs links in Google Sheets

[See sample fields and inputs](../actors/google-jobs-scraper.html)

Four rows can represent only **two distinct application links**. In this [fictional jobs CSV](../sheet-kit/csv/google-jobs-scraper.csv), Harbor Studio appears twice, Field Studio has one link and Cedar Labs has none.

[Try the four rows in the browser](../sheet-kit/?src=guide#google-jobs-scraper) · [Guide en français](offres-emploi-google-sheets.md)

## Keep the link and the job separate

Import the CSV into a blank sheet. The first three columns are `title`, `companyName` and `applyUrl`. Type `review` in D1. Paste this into D2 and fill down.

```
=IF(TRIM(C2)="","Check source",IF(COUNTIF($C$2:C2,C2)>1,"Check repeat","First link"))
```

For this file the expected order is First link, First link, Check source, Check repeat. A repeated link can point to a shared careers page. Open it before removing anything. Two jobs with the same title can also belong to different locations.

## Run a daily check with n8n or Make

1. Choose the [n8n workflow](../workflows/n8n/google-jobs-to-google-sheets.json) or [Make blueprint](../workflows/make/google-jobs.make-blueprint.json). Keep the schedule off. Follow the [connection instructions](../workflows/index.md).
2. Set one city and a search phrase. Review the spending limit on each call. The n8n example appends rows. In Make, add your own sheet destination after the dataset step.
3. Map the three fields above into columns A to C. Keep raw imports on a separate tab. Review yesterday’s and today’s rows together to catch repeats across days.

The example is free. Live collection can incur fees. [Check the Google Jobs inputs and current price](https://apify.com/om_kh/google-jobs-scraper).
