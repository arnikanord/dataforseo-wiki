---
type: API Endpoint
title: Keywords data - Google ads - Keywords for site - Task post
description: Documentation for Keywords data - Google ads - Keywords for site - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_site/task_post
tags: [keywords_data, google_ads, keywords_for_site, task_post]
timestamp: 2026-07-05T18:11:17.215Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint allows you to set asynchronous tasks to retrieve a list of keywords relevant to a specified domain or page, compiled using latest Google Ads API data. It provides detailed metrics such as search volumes, trends, bids, and competition levels, returning up to 2,000 keywords per request.

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `target` | string | **Yes** | The domain name of the target website or the URL of the target page. |
| `target_type` | string | No | Determines target depth. Accepted values: `site` (entire domain) or `page` (specific webpage). Default is `page`. |
| `location_name` | string | No | Full name of the target search engine location (e.g., `London,England,United Kingdom`). |
| `location_code` | integer | No | Integer code of the location (e.g., `2840`). Alternative to `location_name`. |
| `date_from` | string | No | Starting date of the search volume time range (format: `yyyy-mm-dd`). Minimal value is 4 years ago. |
| `postback_url` | string | No | URL where the API will deliver compressed results once the task is completed. |

### Constraints

* **Rate Limits:** Maximum of 2,000 API calls per minute, with a maximum of 100 tasks allowed per individual POST payload. Specifying more than 100 tasks in a call returns error `40006`.
* **Payload Format:** All data must be submitted in JSON format with UTF-8 encoding.
* **Server Timeouts:** If utilizing a `postback_url` or `pingback_url`, your server must respond within 10 seconds; otherwise, the connection is aborted and results must be retrieved manually via the `/tasks_ready` endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
