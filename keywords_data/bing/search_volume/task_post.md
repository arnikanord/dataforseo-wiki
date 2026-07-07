---
type: API Endpoint
title: Keywords data - Bing - Search volume - Task post
description: Documentation for Keywords data - Bing - Search volume - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume/task_post
tags: [keywords_data, bing, search_volume, task_post]
timestamp: 2026-07-05T18:15:36.828Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint schedules a standard task to retrieve historical search volume, local search trends, CPC, and competition data for Bing. Results are processed asynchronously and can be collected later, or delivered automatically via pingbacks/postbacks.

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `keywords` | Array of strings | **Yes** | Up to 1,000 keywords per task. Maximum 100 characters per keyword. |
| `location_name` | String | *Conditionally* | Full search engine location name (e.g., `United States`). Required if `location_code` or `location_coordinate` is omitted. |
| `location_code` | Integer | *Conditionally* | Search engine location code (e.g., `2840`). Required if `location_name` or `location_coordinate` is omitted. |
| `language_name` / `language_code` | String / String | **Yes** | Supported options: `English`/`en`, `French`/`fr`, or `German`/`de`. |
| `device` | String | No | Filter search volume data by device: `all` (default), `mobile`, `desktop`, or `tablet`. |
| `postback_url` / `pingback_url` | String | No | Endpoint URL for receiving task execution results or completion alerts via POST (`gzip` format) or GET requests. |

### Constraints & Limitations
* **Endpoint URL:** `POST https://api.dataforseo.com/v3/keywords_data/bing/search_volume/task_post`
* **Rate Limits:** Maximum of 2,000 API calls per minute, containing no more than 100 tasks per POST call.
* **Date Filters:** Historical search volume trends are capped at a maximum of 24 months.
* **Callback Timeout:** If your `postback_url` or `pingback_url` server fails to respond within 10 seconds, the connection timer will expire and the workflow completes via the `tasks_ready` queue.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
