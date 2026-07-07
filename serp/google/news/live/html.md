---
type: Concept
title: Serp - Google - News - Live - Html
description: Documentation for Serp - Google - News - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/news/live/html
tags: [serp, google, news, live, html]
timestamp: 2026-07-05T17:20:55.914Z
---
<!-- AUTO:breadcrumbs -->
Up: [news overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Live Google News SERP HTML API

The Live Google News SERP HTML API retrieves the raw, unparsed HTML page of Google News search engine results for a specified keyword, location, and language. It allows users to obtain direct search engine data in real-time for customizable depths and locales.

## Important Parameters

* **`keyword` (string, Required):** The search term (up to 700 characters) to query. Certain advanced operators (e.g., `site:`, `filetype:`) multiply the task cost by 5; `cache:` is not supported.
* **`location_code` (integer) / `location_name` (string) / `location_coordinate` (string):** Required identifiers (provide at least one) to define the search location. Coordinates must be structured as `"latitude,longitude,radius"`.
* **`language_code` (string) / `language_name` (string):** Required identifiers (provide at least one) to define the language of the search results (e.g., `en` or `English`).
* **`depth` (integer, Optional):** The number of results to retrieve per SERP. Defaults to `10` with a maximum value of `200`.
* **`os` (string, Optional):** The simulated desktop operating system. Accepted values are `windows` (default) or `macos`.

## Constraints

* **Rate Limits:** Up to 2,000 API calls per minute are allowed.
* **Payload Structure:** Each request is billed individually and must contain exactly one task in the JSON payload array.
* **Platform Constraints:** This API strictly supports search results for desktop devices only.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
