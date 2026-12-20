# Use your own authorized data in seven Apify workflows

If you already have platform access, try a small local sample before scheduling a monitor. This guide covers the **batch JSON input** of seven Actors. The optional [Python helper](direct_source_trial.py) runs on your computer. In live mode it sends requests to the platform you select. It never starts an Apify run or sends credentials to Apify. Existing live searches are unchanged.

[Prepare an existing JSON export for 35 Actors](prepare-batch.html). This separate tool checks your input locally. It does not collect records for you.

## Replay your own saved responses offline

Use Python 3.10+ and only data you have permission to process. Save this fictional example as `page1.json`. Each file is one ordered list of responses for a single target. Never include tokens, URLs with credentials or request headers.

```json
[{"service":"x","path":"tweets/search/recent","response":{"data":[{"id":"123","author_id":"11","text":"Example","created_at":"2026-12-01T12:00:00Z"}]}}]
```

```sh
python direct_source_trial.py x-keyword "coffee" batch.json --saved page1.json
```

Add `page2.json` after `page1.json` to combine pages for the same query. The tool compares identifiers and normalized values, skips identical rows and rejects conflicts. It cannot confirm which query produced a saved response. Keep the original pages separate. A new output file is required.

| Mode | Service | Ordered paths, without query strings |
|---|---|---|
| x-keyword | x | tweets/search/recent |
| x-profile | x | users/by/username/HANDLE then users/ID/tweets |
| reddit-subreddit | reddit | r/COMMUNITY/new |
| reddit-mentions | reddit | search |
| reddit-user | reddit | user/HANDLE/submitted |
| tiktok-profile | tiktok | video/list/ |
| social | youtube | channels then playlistItems for each channel |

Use actual handles and IDs in paths. Each response is the corresponding JSON body. With `--saved` all processing stays on your computer. An empty result, extra response or missing required path stops the conversion. Review the output before any upload. Running an Actor on Apify can incur charges.

## Pick one question

| Question | Mode | Source and scope | Check these results |
|---|---|---|---|
| What are people saying about a keyword? | `x-keyword` | Recent X post search | Text, date, link |
| Which posts received replies? | `x-profile` | Recent posts by one X account | Post, date, reply count |
| What is new in a community? | `reddit-subreddit` | New submissions in one subreddit | Title, community, score |
| Which discussions mention a product? | `reddit-mentions` | Reddit submission search | Text, community, score |
| What has an author published? | `reddit-user` | Submissions by one Reddit user | Type, text, score |
| How did my videos perform? | `tiktok-profile` | Only the TikTok account granting access | Link, views, comments |
| How large is a channel? | `social` | One YouTube handle only | Platform, handle, public subscriber count |

## Try one local sample

Download the helper and use Python 3.10 or later. It needs no additional packages. Use your own approved account and only data you have permission to process and transfer. API fees, quotas and reuse rules apply independently of Apify. Keep credentials in your local environment. Never put them in a shared input, log, repository or support message.

- X requires `X_BEARER_TOKEN` with [read access](https://docs.x.com/x-api/users/get-user-by-username).
- Reddit requires `REDDIT_ACCESS_TOKEN` and commercial permission for this workflow. Set `REDDIT_COMMERCIAL_APPROVED=yes` only after obtaining it. Read the [platform access rules](https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data).
- TikTok requires `TIKTOK_ACCESS_TOKEN` with [video.list authorization](https://developers.tiktok.com/docs/en/display-api-get-started/). Use `me` as the target.
- YouTube requires `YOUTUBE_API_KEY` for the [Data API](https://developers.google.com/youtube/data/sample_requests). Hidden subscriber counts stay blank. Public counts can be rounded.

For example, run one of these commands from the folder containing the helper. A request can use platform credits.

```sh
python direct_source_trial.py social Google channel.json
python direct_source_trial.py x-keyword "public transit" posts.json
python direct_source_trial.py tiktok-profile me videos.json
```

For profile and community modes, supply a short handle or community name instead of a URL. Keep files private. Inspect the generated JSON. It contains at most one page (up to ten posts or videos, or one channel). There is no pagination, comment collection, full X profile card or third-party TikTok lookup. Some posts have no text. A missing count stays missing. Empty results stop the export. The helper has been tested with sample responses and local input handling. Live access depends on your permissions and has not been verified for these seven workflows.

## Use the existing import option

If you have the right to send these records to Apify, choose the matching Actor below. **Replace the entire batch input** with the generated JSON. Do not mix it with the example search. Check that `currentItems` (or `currentProfiles` for YouTube) is populated, and keep monitoring off for this first test. Do not paste credentials. Review the Actor's current pricing before starting. Importing a sample does not establish a live connection, and some live-only enrichments will be absent.

- [x-keyword](https://apify.com/om_kh/twitter-x-search-scraper)
- [x-profile](https://apify.com/om_kh/twitter-x-profile-scraper)
- [reddit-subreddit](https://apify.com/om_kh/reddit-subreddit-scraper)
- [reddit-mentions](https://apify.com/om_kh/reddit-posts-comments-scraper)
- [reddit-user](https://apify.com/om_kh/reddit-user-scraper)
- [tiktok-profile](https://apify.com/om_kh/tiktok-profile-scraper)
- [social](https://apify.com/om_kh/instagram-tiktok-profile-scraper)

[Check an exported result locally](read-results.html) · [Compare two exports](compare-exports.html) · [Back to the catalogue](index.md)
