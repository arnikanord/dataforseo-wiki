---
type: Concept
title: Serp - Yahoo - Organic - Live - Regular
description: Documentation for Serp - Yahoo - Organic - Live - Regular
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/live/regular
tags: [serp, yahoo, organic, live, regular]
timestamp: 2026-07-05T17:52:50.522Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Yahoo Organic Live Regular SERP API

This API provides real-time organic search engine results pages (SERPs) from Yahoo based on designated keywords, locations, and languages. It delivers detailed structured data for rankings, URLs, titles, and descriptions of organic target elements.

---

### Important Request Parameters

| Parameter | Type | Required / Optional | Constraints & Description |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Required** | The target search term. Must encode `%` as `%25` and `+` as `%2B`. |
| `location_name` | string | **Conditional** | Full name of the location (e.g., `London,England,United Kingdom`). Required if `location_code` or `location_coordinate` is omitted. |
| `location_code` | integer | **Conditional** | Numeric location identifier (e.g., `2840`). Required if `location_name` or `location_coordinate` is omitted. |
| `location_coordinate` | string | **Conditional** | GPS coordinates in `"latitude,longitude,radius"` format. Latitude and longitude support up to 7 decimal places; radius must be between `199.9` and `199999` (mm). |
| `language_name` | string | **Conditional** | Full language name (e.g., `English`). Required if `language_code` is omitted. |
| `language_code` | string | **Conditional** | Two-letter language code (e.g., `en`). Required if `language_name` is omitted. |
| `device` | string | Optional | Device type used for the search: `desktop` (default) or `mobile`. |
| `os` | string | Optional | Operating system. For `desktop`: `windows` (default) or `macos`. For `mobile`: `android` (default) or `ios`. |
| `depth` | integer | Optional | Number of results to parse in the SERP. Default is `6`; maximum value is `200`. |
| `max_crawl_pages` | integer | Optional | Number of SERP pages to crawl. Default is `1`; maximum value is `100`. |
| `target` | string | Optional | Filters results for a specific domain, subdomain, or exact URL path. Wildcard character (`*`) is supported. |
| `stop_crawl_on_match` | array | Optional | Array of up to 10 target objects to stop the crawler when a match is found based on `match_value` and `match_type` (`domain`, `with_subdomains`, or `wildcard`). |

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](advanced.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task get · regular](../task_get/regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
