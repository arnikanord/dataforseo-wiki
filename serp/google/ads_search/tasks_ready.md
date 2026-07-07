---
type: API Endpoint
title: Serp - Google - Ads search - Tasks ready
description: Documentation for Serp - Google - Ads search - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/ads_search/tasks_ready
tags: [serp, google, ads_search, tasks_ready]
timestamp: 2026-07-05T17:33:35.515Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads search overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The `Tasks Ready` endpoint provides a list of completed, uncollected SERP task IDs generated using the Standard method without a `postback_url`. It allows users who do not use pingbacks/postbacks to efficiently retrieve completed task metadata before pulling full results using the 'Task GET' endpoint.

---

### Important Parameters

The API supports three GET endpoint variants depending on the desired search engine filter:

*   **Global SERP Tasks**
    `GET https://api.dataforseo.com/v3/serp/tasks_ready`
*   **Search Engine Specific Filter** (e.g., Replace `$se` with `google`, `bing`, etc.)
    `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready`
*   **Google Ads Search Specific**
    `GET https://api.dataforseo.com/v3/serp/google/ads_search/tasks_ready`

#### Key Output Fields
*   **`tasks[].result[].id`** *(string, UUID)*: Unique task identifier of the completed task.
*   **`tasks[].result[].endpoint_regular` / `endpoint_advanced` / `endpoint_html`** *(string)*: Specific endpoints used to retrieve the final SERP data for this task.

---

### Constraints & Limitations

*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Pagination / Capacity:** Retrieves up to **1,000 tasks** per API call.
*   **Data Retention:** Tasks are only available on this list for **3 days (72 hours)** after completion or until they are collected; uncollected tasks are purged after 3 days.
*   **Postback Exclusion:** Tasks containing a specified `postback_url` will not appear on this list unless the postback attempt to your server fails (returns an HTTP status outside the `200-300` range).
*   **Volume Recommendation:** Users processing over 1,000 tasks per minute should use pingbacks/postbacks instead of polling this endpoint due to architectural queue delays.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
