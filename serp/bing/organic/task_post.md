---
type: API Endpoint
title: Serp - Bing - Organic - Task post
description: Documentation for Serp - Bing - Organic - Task post
resource: https://docs.dataforseo.com/v3/serp/bing/organic/task_post
tags: [serp, bing, organic, task_post]
timestamp: 2026-07-05T17:41:00.928Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to schedule tasks to retrieve localized and language-specific Bing organic search engine results (SERP) using a POST request. The tasks are processed asynchronously, and the gathered SERP details can be fetched using a unique task ID or delivered directly via webhook pingbacks/postbacks.

---

### Important Constraints
* **Rate Limits:** Up to 2,000 API calls per minute, with a maximum of 100 tasks contained within a single POST request.
* **Character Limits:** The `keyword` parameter is strictly limited to a maximum of 700 characters. 
* **Targeting Rules:** You must provide either a location identifier (`location_code`, `location_name`, or `location_coordinate`) and language identifier (`language_code` or `language_name`), or supply a direct `url`.
* **Callback Timeout:** If a custom `postback_url` or `pingback_url` is used, your server must respond within 10 seconds to prevent the connection from being aborted.

---

### Key Parameters

#### Required Parameters (Validation Dependent)
* **`keyword`** (string): The search query. Special characters like `%` and `+` must be encoded as `%25` and `%2B` respectively.
* **`location_code`** (integer) / **`location_name`** (string) / **`location_coordinate`** (string): Geographic target for the search query (e.g., `2840`, `London,England,United Kingdom`, or `53.476225,-2.243572`). Required if `url` is not provided.
* **`language_code`** (string) / **`language_name`** (string): Language metadata for the search query (e.g., `en` or `English`). Required if `url` is not provided.
* **`url`** (string): Direct search query URL. Required only if location and language parameters are omitted.
* **`postback_data`** (string): The structure of the payload sent to the callback URL. Required only if `postback_url` is configured; must be `regular`, `advanced`, or `html`.

#### Optional Parameters
* **`depth`** (integer): Parsing depth of results in SERP (default is `10`, maximum is `700`).
* **`priority`** (integer): Task execution speed. `1` for normal priority (default) and `2` for high priority (additional costs apply).
* **`device`** (string): Device target; accepts `desktop` (default) or `mobile`.
* **`os`** (string): Device operating system; accepts `windows` or `macos` (for desktop), and `android` or `ios` (for mobile).
* **`postback_url` / `pingback_url`** (string): Webhook URLs for delivering compressed results (`gzip`) or automated completion notifications.
* **`calculate_rectangles`** (boolean): Set to `true` to calculate pixel rankings (coordinates) for SERP elements (involves an extra charge of $0.0006).

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [live · regular](live/regular.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
