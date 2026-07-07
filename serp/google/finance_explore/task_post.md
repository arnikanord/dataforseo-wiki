---
type: API Endpoint
title: Serp - Google - Finance explore - Task post
description: Documentation for Serp - Google - Finance explore - Task post
resource: https://docs.dataforseo.com/v3/serp/google/finance_explore/task_post
tags: [serp, google, finance_explore, task_post]
timestamp: 2026-07-05T17:34:35.625Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance explore overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Finance Explore SERP API

The Google Finance Explore API delivers real-time financial market and news data directly from the "Explore" tab of Google Finance. This API allows users to set automated search tasks that return localized and language-specific financial intelligence.

---

### Important Parameters

* **`location_code` (integer)** or **`location_name` (string)**: *Required*. The unique location code or full name representing the search engine region (e.g., `2840` or `"London,England,United Kingdom"`).
* **`language_code` (string)** or **`language_name` (string)**: *Required*. The language identifier or full name for the search engine results (e.g., `"en"` or `"English"`).
* **`postback_data` (string)**: *Required if `postback_url` is specified*. The structure/datatype of the payload returned to your server; must be set to `"advanced"` or `"html"`.
* **`news_type` (string)**: *Optional*. Filter for financial news categories featuring `"top_stories"` (default), `"local_market"`, or `"world_markets"` (Note: choosing local or world markets doubles the credit charge of the task).

---

### Constraints

* **Rate Limits**: Supports a maximum of 2,000 API calls per minute, with each individual POST request containing no more than 100 task objects.
* **Timeout & Payload limits**: Tasks containing more than 100 elements in a single post request will return a `40006` error. Additionally, your postback/pingback server must respond within 10 seconds to avoid connection timeouts.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
