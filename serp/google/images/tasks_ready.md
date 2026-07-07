---
type: API Endpoint
title: Serp - Google - Images - Tasks ready
description: Documentation for Serp - Google - Images - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/images/tasks_ready
tags: [serp, google, images, tasks_ready]
timestamp: 2026-07-05T17:23:18.119Z
---
<!-- AUTO:breadcrumbs -->
Up: [images overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Tasks Ready endpoint retrieves a list of completed, uncollected SERP API task IDs that were submitted without a `postback_url` (or where the postback delivery failed). These tasks can then be fetched using the corresponding 'Task GET' endpoints.

### Key Constraints & Rules
*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Performance Limit:** Recommended only if your system requires collecting fewer than 1000 tasks per minute; higher volume users should use pingbacks/postbacks.
*   **Data Retention:** Tasks are automatically cleared from the list once collected or after **3 days** (72 hours) from completion.
*   **Postback Exception:** If a `postback_url` is configured and successfully returns an HTTP response code between `200` and `300`, the task will not appear in this list.

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | Integer | The total number of tasks returned in the payload (up to 1,000 per call). |
| `tasks` | Array | Array of objects containing metadata about the returned tasks. |
| `tasks[].id` | String | Unique task identifier in UUID format. |
| `tasks[].result[].id` | String | Unique ID of the completed task ready for payload collection. |
| `tasks[].result[].endpoint_regular` | String | The URL endpoint path to use for collecting Regular SERP results. |
| `tasks[].result[].endpoint_advanced` | String | The URL endpoint path to use for collecting Advanced SERP results. |
| `tasks[].result[].endpoint_html` | String | The URL endpoint path to use for collecting HTML SERP results. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
