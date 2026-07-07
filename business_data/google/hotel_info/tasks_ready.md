---
type: API Endpoint
title: Business data - Google - Hotel info - Tasks ready
description: Documentation for Business data - Google - Hotel info - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_info/tasks_ready
tags: [business_data, google, hotel_info, tasks_ready]
timestamp: 2026-07-05T19:24:00.521Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of IDs for completed Google Hotel Info tasks that have not yet been collected. It is designed as an alternative poll-based method for users who do not implement postback URLs to track task completion status.

---

### Important Parameters

#### Path Parameters
*   `$se` *(string)*: Optional. Allows you to specify a search engine name to filter the list of completed tasks (e.g., `google`).

#### Response Parameters
*   `tasks` *(array)*: Contains metadata regarding the system response and execution metrics.
*   `result` *(array)*: Contains the list of completed task definitions.
    *   `id` *(string)*: The unique task identifier formatted as a UUID.
    *   `endpoint` *(string)*: The specific URL to use for collecting the results of the completed task.

---

### Constraints & Limitations
*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Pagination:** Each API call returns a maximum of **1,000 tasks**. 
*   **Time To Live (TTL):** Tasks remain in the ready queue for only **three days (72 hours)** after completion; uncollected tasks are removed from the queue after this period.
*   **Postback Exclusion:** If a `postback_url` was specified during task creation, completed task IDs will not appear here unless the postback attempt to your server fails (returning an HTTP status code outside of the `200–300` range).
*   **High-Volume Recommendation:** Due to minor architecture update delays, users requiring over **1,000 tasks per minute** should use pingbacks/postbacks instead of polling this endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
