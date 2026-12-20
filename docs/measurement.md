---
title: "How the catalogue counts visits"
---
[Catalogue home](index.md)

# How the catalogue counts visits

We count page openings on Actor pages, sample views and CSV downloads, and clicks to Apify on selected catalogue pages. A click tells us a link was used. Only Apify can report a run or revenue. The workflow guide counts clicks to Apify by Actor. Its search terms, filters, costs and row counts stay in the browser.

The counter keeps a daily total for each Actor, page type and action. On tagged CSV checker links, the page type includes a fixed campaign label (SilentCoreTech, Apify, LinkedIn, guide, n8n or Make). This counts a tagged opening and subsequent clicks to Apify on that page. Anyone can share a tagged link. The label cannot identify a visitor or confirm a sale. Other query values are discarded. It sets no cookies and stores no visitor IDs. The browser sends the Actor name, page type and action without a referrer. Cloudflare processes the network request. The counter does not save IP addresses, file names, uploaded rows, search terms or contact details. GitHub hosts this site.

Selecting a local CSV in the checker stops its counter. Selecting a local JSON file in the export reader disables counting for the rest of that reader page session. Your JSON stays in your browser. Global Privacy Control and Do Not Track are respected. You can also block requests to the counter. The catalogue works without it.

The [CSV checker](sheet-kit/) processes files locally. The online checker and its spreadsheet guides count clicks on links to Apify under the same rules. The downloadable kit includes no counter. The kit never sends your rows or file name to the catalogue.
