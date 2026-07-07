---
type: API Endpoint
title: Keywords data - Bing - Keywords for site - Task post
description: Documentation for Keywords data - Bing - Keywords for site - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keywords_for_site/task_post
tags: [keywords_data, bing, keywords_for_site, task_post]
timestamp: 2026-07-05T18:18:10.615Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint allows you to programmatically set a background task to retrieve up to 3,000 keywords relevant to a specified website or webpage domain using Bing search data. Along with the keyword suggestions, you will obtain essential search metrics including historical search volume dynamics for up to 24 months, cost-per-click, and paid search competition levels.

### Endpoint
`POST https://api.dataforseo.com/v3/keywords_data/bing/keywords_for_site/task_post`

### Important Constraints
*   **Payload Volume:** Up to 2,000 API calls per minute, with a maximum of 100 tasks per single POST request body.
*   **Target Domain:** The `target` parameter must be a valid domain or webpage URL.
*   **Location Mutex:** You must provide exactly one location identifier: `location_name`, `location_code`, or `location_coordinate`.
*   **Language Mutex:** You must specify either `language_name` (supported: `English`, `French`, `German`) or `language_code` (supported: `en`, `fr`, `de`).
*   **Negative Keywords:** A maximum of 200 terms can be specified in the `keywords_negative` array to be excluded from the results.

### Key Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `target` | string | **Yes** | The destination URL or target domain to scan for keywords. |
| `location_name` | string | **Conditionally** | Full name of search engine location (e.g., `London,England,United Kingdom`). |
| `location_code` | integer | **Conditionally** | Unique location integer code (e.g., `2840`). |
| `location_coordinate` | string | **Conditionally** | GPS code formatted as `"latitude,longitude"`. |
| `language_name` | string | **Conditionally** | Full name of search engine language (`English`, `French`, `German`). |
| `language_code` | string | **Conditionally** | Two-letter language code (`en`, `fr`, `de`). |
| `keywords_negative` | array | No | Exclude list containing up to 200 elements. |
| `postback_url` | string | No | Callback URL to receive task results via a compressed GZIP POST request once the task is completed. |
| `pingback_url` | string | No | GET notification URL to fire once processing finishes. |

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
