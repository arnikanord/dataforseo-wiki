---
type: Concept
title: Serp - Bing - Organic - Live - Html
description: Documentation for Serp - Bing - Organic - Live - Html
resource: https://docs.dataforseo.com/v3/serp/bing/organic/live/html
tags: [serp, bing, organic, live, html]
timestamp: 2026-07-05T17:42:50.720Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Live Bing Organic SERP HTML API

The Live Bing Organic SERP HTML API retrieves the raw, unparsed HTML page of Bing search engine results for a specified keyword, location, and language in real-time. This live endpoint charges your account per request and supports a maximum rate of 2,000 API calls per minute.

---

### Important Parameters & Constraints

#### Required HTTP Headers
*   `Authorization`: Basic Authentication formatted as `Basic [your_api_credentials_base64]`.
*   `Content-Type`: `application/json`

#### Main Body Parameters (JSON Array)
Your POST request body must contain a JSON array with exactly **one** task object containing the following parameters:

*   **`keyword`** *(string, Required)*: The search term (up to 700 characters). Decodes `%##` and converts `+` to spaces (use `%2B` for literal `+` and `%25` for literal `%`).
*   **`location_code`** *(integer, Required if `location_name` or `location_coordinate` is not provided)*: The unique numeric code representing the target geographic location.
*   **`location_name`** *(string, Required if `location_code` or `location_coordinate` is not provided)*: Full name of the target location (e.g., `"London,England,United Kingdom"`).
*   **`location_coordinate`** *(string, Required if `location_code` or `location_name` is not provided)*: GPS coordinates formatted as `"latitude,longitude"` (maximum of 7 decimal places).
*   **`language_code`** *(string, Required if `language_name` is not provided)*: The language code for the search results (e.g., `"en"`).
*   **`language_name`** *(string, Required if `language_code` is not provided)*: The full name of the language (e.g., `"English"`).
*   **`depth`** *(integer, Optional)*: Maximum number of results to fetch in the SERP. Default is `10`; maximum is `200`. Note that additional fees may apply for results above depth 10.
*   **`device`** *(string, Optional)*: The device type to emulate. Accepted values are `desktop` (default) or `mobile`.
*   **`os`** *(string, Optional)*: The operating system of the emulated device. For `desktop`: `windows` (default) or `macos`. For `mobile`: `android` (default) or `ios`.
*   **`max_crawl_pages`** *(integer, Optional)*: Number of SERP pages to crawl. Default is `1`; maximum is `100`.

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
