---
title: "Google Jobs API — Salary, Apply Links and Job Postings as JSON"
description: "Get Google Jobs results by API for any keyword and city: salary as numbers, posted date, remote or on-site, company, description and every apply link, as JSON or CSV."
---

[← All guides](index.md) · [All Actors](../all-actors.md)

# Google Jobs API — Salary, Apply Links and Job Postings as JSON

[See sample fields and inputs](../actors/google-jobs-scraper.html)

## Plan a salary search before you spend

For recruiting teams comparing offers in one US city. Start with 20 results. Check which employers publish pay, open their application links and decide whether a larger search is worth buying.

**Chicago benchmark.** On December 24, 2026, our data analyst search returned 13 of 20 jobs with numeric pay and 20 full descriptions. [Compare the same search across four tools](best-google-jobs-scraper.md). Salary coverage varies.

<div id="job-budget" style="border:1px solid #819aa8;border-radius:12px;padding:1rem;margin:1rem 0">
<strong>Build one US search</strong>
<p>Change the role, city or plan. This preview runs on your device. It never starts an Actor.</p>
<form id="gj-form" style="display:grid;gap:.8rem">
<label>Role <input id="gj-role" maxlength="100" required value="data analyst" style="width:100%"></label>
<label>City and state <input id="gj-city" maxlength="100" required value="Chicago, IL" style="width:100%"></label>
<label>Job limit (1–140) <input id="gj-limit" type="number" min="1" max="140" step="1" required value="20"></label>
<label>Apify plan <select id="gj-plan"><option value="2.5">Free</option><option value="2.125">Bronze</option><option value="1.75">Silver</option><option value="1.375">Gold</option></select></label>
<label><input id="gj-new" type="checkbox"> Remember this search and return only new jobs on repeat runs</label>
<output id="gj-fee" aria-live="polite" style="font-weight:bold"></output>
<pre id="gj-input" style="white-space:pre-wrap;overflow-wrap:anywhere"></pre>
<button type="button" id="gj-copy" disabled>Copy search JSON</button>
<span id="gj-status" role="status"></span>
</form>
<noscript>Use the example and fee table below.</noscript>
<p><a href="https://apify.com/om_kh/google-jobs-scraper">Open Google Jobs on Apify</a> → paste the JSON into Input → check Pricing and set Maximum cost per run before starting.</p>
</div>
<script>
(function () {
  const field = name => document.getElementById('gj-' + name);
  const form = field('form');
  function preview() {
    const role = field('role').value.trim(), city = field('city').value.trim();
    const n = Number(field('limit').value), rate = Number(field('plan').value);
    field('status').textContent = '';
    field('copy').disabled = true;
    field('input').textContent = '';
    if (!role || !city || !Number.isInteger(n) || n < 1 || n > 140) {
      field('fee').textContent = 'Enter a role, a city and a whole number from 1 to 140.';
      return;
    }
    const free = rate === 2.5 ? Math.min(5, Math.floor(n / 2)) : 0;
    const fee = (n - free) * rate / 1000;
    field('fee').textContent = 'If ' + n + ' jobs are delivered, ' + (n-free) + ' are billable. Estimated result fee $' + fee.toFixed(6) + ' USD.';
    field('input').textContent = JSON.stringify({queries:[role], locations:[city], country:'us', language:'en', maxJobsPerSearch:n, onlyNewJobs:field('new').checked}, null, 2);
    field('copy').disabled = false;
  }
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('input', preview);
  field('copy').addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(field('input').textContent);
      field('status').textContent = 'Copied. Paste into the JSON input on Apify.';
    } catch {
      field('status').textContent = 'Select and copy the JSON shown above.';
    }
  });
  preview();
})();
</script>

**Result fees in USD on December 30, 2026** for one search, excluding any separate platform costs. This estimate does not set a spending cap. Check live pricing before use.

| Delivered | Free plan, billable | Free plan cost | Bronze cost |
|---|---|---|---|
| 5 | 3 | $0.0075 | $0.010625 |
| 20 | 15 | $0.0375 | $0.0425 |
| 100 | 95 | $0.2375 | $0.2125 |

On Free, up to five jobs are free, limited to half the delivered jobs rounded down. One job costs $0.0025. Paid plans charge for every delivered job at the applicable rate. The first run with `onlyNewJobs` establishes the list. Keep the same search for subsequent runs.

**Before expanding the search**, export JSON and [review the rows locally](../read-results.html#google-jobs-scraper). Compare `salaryYearlyMin` and `salaryYearlyMax` only for jobs with known pay in the same currency. Hourly pay is scaled to 2,080 hours per year. Check the original description and skip blank salaries when calculating a median.

## Is there a Google Jobs API?

Google does not sell a public API that returns the Google Jobs search results, so use the **Google Jobs API** robot on Apify. Give it a job title or keyword and a city; it searches Google Jobs (which gathers LinkedIn, Indeed, Glassdoor, ZipRecruiter and company sites) and returns one row per job: title, company, location, posted date, job type, salary split into min / max / period when the employer published it, description and every "Apply on" link. An only-new-jobs mode returns just the jobs you have not seen yet.

**Try it:** [Google Jobs API on Apify](https://apify.com/om_kh/google-jobs-scraper) — click *Try for free*, the input is prefilled.

## Step by step

1. Open [Google Jobs API](https://apify.com/om_kh/google-jobs-scraper) and click **Try for free** (an Apify account is free).
2. Paste this input (or fill the form):

```json
{
  "queries": [
    "data analyst"
  ],
  "locations": [
    "Chicago"
  ],
  "maxJobsPerSearch": 20
}
```

3. Click **Start**. Download the results as JSON, CSV or Excel, or read them from the API.

## From Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/google-jobs-scraper").call(run_input={
  "queries": [
    "data analyst"
  ],
  "locations": [
    "Chicago"
  ],
  "maxJobsPerSearch": 20
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## With one HTTP call (cURL)

Set the APIFY_TOKEN environment variable privately before running. This request can incur charges.

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~google-jobs-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["data analyst"], "locations": ["Chicago"], "maxJobsPerSearch": 20}'
```

## What you get

- `title`
- `companyName`
- `location`
- `jobCity`
- `jobCountry`
- `workArrangement`
- `employmentType`
- `salaryYearlyMin`
- `salaryYearlyMax`
- `salaryPeriod`
- `postedAt`
- `via`
- `applyUrl`

## Price

Pay per job delivered; see the Pricing tab of the robot for today's price. On Free the allowance is at most five jobs, capped at half the delivered count rounded down. Set `maxTotalChargeUsd` to cap a run.

## Use cases

- Job boards and aggregators that need fresh listings
- Salary benchmarks by city and title
- Daily alerts on new jobs for a search
- AI agents that look up open roles

## From an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/google-jobs-scraper` as a tool.
The agent sends the same JSON input and gets the rows back.

## FAQ

**Does it invent salaries?**  
No. Salary fields are filled only when the employer or Google published a salary.

**How many jobs per search?**  
Set a limit of 1 to 140 per search in a standard run. Fewer results may be available.

**Do I need a Google account or API key?**  
No.

## Related

- [ATS Jobs API - 122 ATS: Greenhouse, Lever, Workday Jobs](https://apify.com/om_kh/ats-jobs-api)
- [Company Careers Page Scraper - Jobs from Any Career Site](https://apify.com/om_kh/careers-page-scraper)

<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Is there a Google Jobs API?", "acceptedAnswer": {"@type": "Answer", "text": "Google does not sell a public API that returns the Google Jobs search results, so use the Google Jobs API robot on Apify. Give it a job title or keyword and a city; it searches Google Jobs (which gathers LinkedIn, Indeed, Glassdoor, ZipRecruiter and company sites) and returns one row per job: title, company, location, posted date, job type, salary split into min / max / period when the employer published it, description and every \"Apply on\" link. An only-new-jobs mode returns just the jobs you have not seen yet."}}, {"@type": "Question", "name": "Does it invent salaries?", "acceptedAnswer": {"@type": "Answer", "text": "No. Salary fields are filled only when the employer or Google published a salary."}}, {"@type": "Question", "name": "How many jobs per search?", "acceptedAnswer": {"@type": "Answer", "text": "Set a limit of 1 to 140 per search in a standard run. Fewer results may be available."}}, {"@type": "Question", "name": "Do I need a Google account or API key?", "acceptedAnswer": {"@type": "Answer", "text": "No."}}]}
</script>
