---
type: API Endpoint
title: Serp - Google - Search by image - Task post
description: Documentation for Serp - Google - Search by image - Task post
resource: https://docs.dataforseo.com/v3/serp/google/search_by_image/task_post
tags: [serp, google, search_by_image, task_post]
timestamp: 2026-07-05T17:24:56.234Z
---
<!-- AUTO:breadcrumbs -->
Up: [search by image overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Search By Image SERP API allows you to submit tasks to search for up to 100 search engine results based on a specified image URL, customized by geographic location and language settings. Users can submit payloads via JSON and choose between normal and high execution priorities for retrieving results.

---

### Important Parameters

#### Required Parameters
*   **`image_url`** (string, required): The direct URL of the image you want to base your search results on.
*   **`location_code`** (integer, required if no other location identifier is provided): The unique code representing the target search engine location (e.g., `2840`).
*   **`location_name`** (string, required if no other location identifier is provided): The full name of the target search location (e.g., `London,England,United Kingdom`).
*   **`location_coordinate`** (string, required if no other location identifier is provided): GPS coordinates formatted as `"latitude,longitude,radius"`.
*   **`language_code`** (string, required if `language_name` is omitted): Represented by standard shorthand codes (e.g., `en`).
*   **`language_name`** (string, required if `language_code` is omitted): The full name of the target search language (e.g., `English`).
*   **`postback_data`** (string, required if `postback_url` is used): Defines the payload type returned to your server (`advanced` or `html`).

#### Optional Parameters
*   **`priority`** (integer): Task execution speed. `1` is normal (default); `2` is high priority (incurs extra charges).
*   **`pingback_url`** (string): GET notification endpoint triggered upon task completion.
*   **`postback_url`** (string): Endpoint for gzip-compressed POST delivery of task results.
*   **`max_crawl_pages`** (integer): Limits the number of SERP pages to crawl (maximum: `100`).
*   **`calculate_rectangles`** (boolean): Calculates pixel rankings for visual elements on the page (doubles the cost per task if `true`).

---

### Key Constraints and Limits
*   **Protocol & Format:** All requests must be sent as JSON in UTF-8 format via HTTP `POST`.
*   **Rate Limits:** Users can make up to **2,000 API calls per minute**.
*   **Batch Size:** Each API call must contain **no more than 100 tasks**. Batches exceeding this limit will trigger a `40006` error for the overflowed tasks.
*   **Webhook Timeout:** If your webhook server (`pingback_url`/`postback_url`) fails to respond within **10 seconds**, the connection is aborted, and results must be actively retrieved from the "Tasks Ready" endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
