---
type: Concept
title: Serp - Google - Organic - Live - Html
description: Documentation for Serp - Google - Organic - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/organic/live/html
tags: [serp, google, organic, live, html]
timestamp: 2026-07-05T17:14:30.636Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **Live Google Organic SERP HTML API** provides the raw HTML page of Google search engine results matching a specified keyword, location, and language. Users can customize search parameters, target devices, and crawler behavior to retrieve real-time SERP documents.

---

### Important Parameters

#### Request Parameters
*   `keyword` (string, **Required**): The target search query (up to 700 characters). Special characters must be properly URL-encoded (e.g., `%` to `%25` and `+` to `%2B`).
*   `location_code` / `location_name` / `location_coordinate` (integer/string, **Required**): Specifies the geographic location for the search. Only one of these mutually exclusive fields must be provided.
*   `language_code` / `language_name` (string, **Required**): Specifies the language of the search engine interface. Only one of these mutually exclusive fields must be provided.
*   `device` (string, Optional): Specifies the targeted device type, taking either `desktop` (default) or `mobile`.
*   `depth` (integer, Optional): The total number of organic results to grab (default is `10`, maximum is `200`). 
*   `stop_crawl_on_match` (array, Optional): Stops search crawling upon encountering specific domains or subdomains defined in a matching rules array (up to 10 targets).

#### Response Parameters
*   `tasks.result` (array): Contains metadata about the completed search request.
*   `tasks.result.items` (array): Contains the returned HTML content.
    *   `html` (string): The raw HTML code of the scraped Google organic SERP.
    *   `page` (integer): The index sequence of the returned page.

---

### Constraints & Rules
*   **Method:** Must be sent via a `POST` request with JSON format (UTF-8 encoding).
*   **Request Limits:** Supports up to 2,000 API calls per minute, with each request restricted to containing exactly **one** task.
*   **Search Query Surcharges:** Using search operators (such as `site:`, `link:`, `filetype:`, etc.) in the `keyword` field multiplies the base task rate by **5**.
*   **AI Overview Surcharge:** Setting `load_async_ai_overview` to `true` incurs an additional flat billing fee of `$0.002` per request if the element is successfully parsed.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [live · regular](regular.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task get · regular](../task_get/regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
