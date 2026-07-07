---
type: API Endpoint
title: Serp - Bing - Organic - Tasks ready
description: Documentation for Serp - Bing - Organic - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/bing/organic/tasks_ready
tags: [serp, bing, organic, tasks_ready]
timestamp: 2026-07-05T17:41:29.017Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### About the Tasks Ready API

This endpoint retrieves a list of completed, uncollected SERP API tasks that were submitted using the Standard method without a `postback_url`. It allows you to obtain the unique task IDs necessary for fetching detailed search results using the 'Task GET' endpoint.

---

### Important Parameters

*   **`$se`** *(string, Path Parameter)*: The search engine name (e.g., `bing`, `google`) used to filter completed tasks.
*   **Result Fields:**
    *   **`tasks[].result[].id`** *(string)*: Unique task identifier in UUID format required to fetch task results.
    *   **`tasks[].result[].endpoint_regular` / `endpoint_advanced` / `endpoint_html`** *(string)*: Specific API endpoint URLs available for collecting the structured results.

---

### Constraints & Limitations

*   **Rate Limits:** Up to 20 API calls per minute.
*   **Response Limits:** Each API call returns a maximum of 1,000 tasks.
*   **Retention Period:** Tasks are only stored on the list for up to 3 days after completion; once collected, they are permanently removed from the list.
*   **Postback Limitation:** Tasks configured with a `postback_url` will not appear on this list unless your postback server failed (returned a non-2xx HTTP code). 
*   **Volume Recommendation:** Users requiring more than 1,000 tasks per minute should use postbacks/pingbacks instead of polling this endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [live · regular](live/regular.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
