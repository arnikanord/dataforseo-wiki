---
type: Concept
title: Serp - Yahoo - Organic - Live - Html
description: Documentation for Serp - Yahoo - Organic - Live - Html
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/live/html
tags: [serp, yahoo, organic, live, html]
timestamp: 2026-07-05T17:53:25.422Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Live Yahoo Organic SERP HTML API

The Live Yahoo Organic SERP HTML API retrieves the raw, real-time HTML source of Yahoo search engine results pages based on parameters like keyword, location, and language. It allows developers to customize the device type, operating system, and crawling depths to fetch precise search engine results.

### Endpoint
`POST https://api.dataforseo.com/v3/serp/yahoo/organic/live/html`

### Important Constraints
* **Rate Limits:** Up to 2,000 API calls per minute.
* **Payload Limit:** Each request can contain only one task inside the task payload array.
* **Keyword Constraints:** Maximum of 700 characters; special characters (`+` and `%`) must be URL-encoded (`%2B` and `%25`).
* **Location & Language:** You must choose exactly one targeting identifier method (e.g., `location_name`, `location_code`, or `location_coordinate` and `language_name` or `language_code`).

### Most Important Parameters

| Parameter | Type | Required/Optional | Description |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Required** | The target search term (up to 700 characters). |
| `location_name` | string | **Conditional** | Full name of search engine location (e.g., `London,England,United Kingdom`). Required if `location_code` or `location_coordinate` is blank. |
| `location_code` | integer | **Conditional** | Unique search engine location code (e.g., `2840`). Required if `location_name` or `location_coordinate` is blank. |
| `language_name` | string | **Conditional** | Full name of search engine language (e.g., `English`). Required if `language_code` is blank. |
| `language_code` | string | **Conditional** | Search engine language code (e.g., `en`). Required if `language_name` is blank. |
| `device` | string | Optional | Device type used to retrieve results: `desktop` (default) or `mobile`. |
| `depth` | integer | Optional | Parsing depth (number of results in SERP). Default: `10`, maximum: `200`. Additional charges apply for depth > 10. |
| `stop_crawl_on_match` | array | Optional | Array of up to 10 target objects (each with a `match_type` and `match_value`) used to halt crawling when a specific domain is encountered. |

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](advanced.md)
- [live · regular](regular.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task get · regular](../task_get/regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
