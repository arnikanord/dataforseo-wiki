---
type: Concept
title: Serp - Google - Organic - Live - Regular
description: Documentation for Serp - Google - Organic - Live - Regular
resource: https://docs.dataforseo.com/v3/serp/google/organic/live/regular
tags: [serp, google, organic, live, regular]
timestamp: 2026-07-05T17:14:10.714Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Google Organic SERP Regular API

This API endpoint provides real-time search engine results page (SERP) data from Google for specified keywords, locations, and languages. It is designed to deliver fast, live data on organic listings, paid ads, and featured snippets tailored to specific device types and coordinate-level targets.

---

### Http Method & Endpoint
`POST https://api.dataforseo.com/v3/serp/google/organic/live/regular`

---

### Important Request Parameters

| Parameter | Type | Required? | Constraints / Description |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Yes** | Up to 700 characters. Specific advanced search operators (e.g., `site:`, `filetype:`) multiply the task cost by 5. |
| `location_code` | integer | **Conditional** | Required if `location_name` or `location_coordinate` is not specified. Code obtained from the geographic locations endpoint. |
| `location_name` | string | **Conditional** | Required if `location_code` or `location_coordinate` is not specified. Full name of the geographic location (e.g., `"London,England,United Kingdom"`). |
| `location_coordinate`| string | **Conditional** | Required if `location_name` or `location_code` is not specified. Formatted as `"latitude,longitude,radius"`. |
| `language_code` | string | **Conditional** | Required if `language_name` is not specified. Two-letter language identifier (e.g., `"en"`). |
| `language_name` | string | **Conditional** | Required if `language_code` is not specified. Full language name (e.g., `"English"`). |
| `device` | string | No | Allowed values: `desktop` (default) or `mobile`. |
| `depth` | integer | No | Depth of results retrieved. Default is `10`; maximum is `200`. Account is billed per every 10 results. |
| `stop_crawl_on_match` | array | No | Up to 10 target objects containing `match_type` and `match_value` to halt the crawl early once specified conditions are met. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task get · regular](../task_get/regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
