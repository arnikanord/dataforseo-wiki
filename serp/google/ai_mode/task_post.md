---
type: API Endpoint
title: Serp - Google - Ai mode - Task post
description: Documentation for Serp - Google - Ai mode - Task post
resource: https://docs.dataforseo.com/v3/serp/google/ai_mode/task_post
tags: [serp, google, ai_mode, task_post]
timestamp: 2026-07-05T17:15:10.710Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai mode overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google AI Mode SERP API

The Google AI Mode SERP API allows users to set and schedule search engine result page (SERP) scraping tasks specifically targeting Google's AI Mode feature. Results can be retrieved later using unique task identifiers or sent directly via configured webhook notifications.

## Important Parameters

### Required Parameters
* **`keyword` (string, max 700 chars):** The actual search query. Special characters like `%` and `+` must be encoded as `%25` and `%2B` respectively.
* **`location_code` (integer) OR `location_name` (string) OR `location_coordinate` (string):** Identifies the target geographical location. Coordinates must be provided in the `"latitude,longitude,zoom"` format.
* **`language_code` (string) OR `language_name` (string):** Specifies the target language for the search results.

### Optional Parameters
* **`priority` (integer):** Task execution speed. `1` is normal (default); `2` is high priority (incurs extra charges).
* **`device` (string):** The device type for SERP results. Can be `desktop` (default) or `mobile`.
* **`os` (string):** The operating system of the device (`windows`, `macos` for desktop; `android`, `ios` for mobile).
* **`pingback_url` / `postback_url` (string):** Specific target URLs to receive a GET notification or a compressed gzip POST payload of the results once the task is complete.
* **`calculate_rectangles` (boolean):** Calculates pixel-based rankings and coordinates for visual SERP elements. Setting this to `true` doubles the task cost.

## Constraints

* All payloads must be sent in **JSON format with UTF-8 encoding** using a **POST** request.
* A single API post call can contain a maximum of **100 tasks**.
* There is a rate limit of **2,000 API calls per minute**.
* Server response timeout for postback and pingback endpoints is **10 seconds**; otherwise, the connection aborts and results move to the "Tasks Ready" list.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
