---
type: API Endpoint
title: App data - Apple - App info - Tasks ready
description: Documentation for App data - Apple - App info - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/apple/app_info/tasks_ready
tags: [app_data, apple, app_info, tasks_ready]
timestamp: 2026-07-05T19:17:10.625Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected Apple App Info tasks that were processed without a `postback_url`. It allows users to obtain task UUIDs which can subsequently be used to fetch the detailed results via Task GET endpoints.

---

### Endpoints
*   `GET https://api.dataforseo.com/v3/app_data/apple/app_info/tasks_ready` (Specific to Apple App Info)
*   `GET https://api.dataforseo.com/v3/app_data/tasks_ready` (All App Data APIs)

---

### Important Constraints & Rate Limits
*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Response Limits:** Each API call returns up to **1,000 tasks** completed within the previous **3 days**.
*   **Data Retention:** Tasks are automatically deleted from the queue once collected, or after **3 days** if left uncollected.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback attempt failed (returned HTTP statuses outside the `200-300` range).
*   **High-Volume Recommendation:** If you process more than 1,000 tasks per minute, use pingbacks/postbacks instead of polling this endpoint due to architectural queue delays.

---

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | Array | Contains parent-level task details and execution metadata. |
| `tasks[].id` | String | Unique tasks locator formatted as a UUID. |
| `tasks[].result` | Array | Lists completed task markers available for download. |
| `tasks[].result[].id` | String | Target identifier used to retrieve the final dataset. |
| `tasks[].result[].endpoint_advanced` | String | The direct GET URL required to collect this task's results payload. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
