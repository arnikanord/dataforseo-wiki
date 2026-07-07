---
type: Concept
title: Serp - Google - Images - Live - Html
description: Documentation for Serp - Google - Images - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/images/live/html
tags: [serp, google, images, live, html]
timestamp: 2026-07-05T17:24:27.615Z
---
<!-- AUTO:breadcrumbs -->
Up: [images overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Live Google Images SERP HTML API retrieves the raw HTML content of the search engine results page (SERP) containing up to 100 image results for a specified keyword. Operating in real-time, it allows users to customize geography and language parameters to receive localized search pages.

---

### Important Parameters

* **`keyword`** (string) — *Required*. The search query, up to 700 characters. Specific advanced search operators (e.g., `site:`, `filetype:`) will quintuple (x5) the task cost, and the `cache:` parameter is not supported.
* **`location_code`** (integer) or **`location_name`** (string) or **`location_coordinate`** (string) — *Required*. Geolocation specifications. You must provide exactly one of these identifiers to define the search location.
* **`language_code`** (string) or **`language_name`** (string) — *Required*. Language settings. You must provide exactly one of these parameter types to define the search language.
* **`depth`** (integer) — *Optional*. Number of parsed results. Defaults to `100`, with a maximum allowed limit of `200`.

---

### Constraints and Billing Rules

* **Device Restriction**: This API strictly generates search results for **desktop only** (supporting `windows` or `macos` via the `os` parameter).
* **Billing Unit**: Your account is billed per SERP returned containing up to 100 results. Setting a depth above 100 may result in additional charges since billings apply per page of results.
* **Rate Limits**: The system accepts a maximum of 2,000 API calls per minute, with each Live SERP request constrained to exactly one task.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
