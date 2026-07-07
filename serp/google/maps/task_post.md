---
type: API Endpoint
title: Serp - Google - Maps - Task post
description: Documentation for Serp - Google - Maps - Task post
resource: https://docs.dataforseo.com/v3/serp/google/maps/task_post
tags: [serp, google, maps, task_post]
timestamp: 2026-07-05T17:16:45.616Z
---
<!-- AUTO:breadcrumbs -->
Up: [maps overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to set tasks for retrieving Google Maps SERP data up to a depth of 700 results, tailored to specific locations and languages. It supports both synchronous data retrieval via task IDs and asynchronous delivery using pingbacks or postbacks.

---

### Core Endpoint & Request Constraints

* **HTTP Method & URL:** `POST https://api.dataforseo.com/v3/serp/google/maps/task_post`
* **Format:** JSON (UTF-8 encoded payload).
* **Rate Limits:** Maximum of 2,000 API calls per minute; each POST request must contain no more than 100 tasks (excess tasks return error `40006`).

---

### Key Parameters

#### Required Parameters
* **`keyword` (string, max 700 chars):** The search term (e.g., `"pizza"`).
* **Location (Specify one of these three):**
  * **`location_code` (integer):** The search engine location code (e.g., `2840`).
  * **`location_name` (string):** The full location name (e.g., `"London,England,United Kingdom"`).
  * **`location_coordinate` (string):** GPS coordinates formatted as `"latitude,longitude,zoom"` (e.g., `"52.6178549,-155.352142,20z"`).
* **Language (Specify one of these two):**
  * **`language_code` (string):** The language code (e.g., `"en"`).
  * **`language_name` (string):** The full language name (e.g., `"English"`).

#### Optional & Callback Parameters
* **`depth` (integer):** Maximum results to parse. Default is `100`; maximum is `700`. *Note: Accounts are billed per 100 results.*
* **`device` (string):** Device target. Allowed values: `desktop` (default) or `mobile` (returns max 20 results).
* **`priority` (integer):** Task processing speed. `1` for normal execution (default) or `2` for high priority (additional charges apply).
* **`postback_url` (string):** Target URL where results will be pushed via a compressed Gzip POST.
* **`postback_data` (string):** Must be set to `"advanced"` if `postback_url` is used.
* **`pingback_url` (string):** Target URL where a GET request will notify you when processing completes.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
