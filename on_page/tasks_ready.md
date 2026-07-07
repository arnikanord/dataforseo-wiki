---
type: API Endpoint
title: On page - Tasks ready
description: Documentation for On page - Tasks ready
resource: https://docs.dataforseo.com/v3/on_page/tasks_ready
tags: [on_page, tasks_ready]
timestamp: 2026-07-05T18:46:15.821Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### On-Page Tasks Ready API

This endpoint retrieves a list of completed On-Page tasks whose results have not yet been collected. It allows you to efficiently track and fetch pending data without being charged for the status check itself.

#### Key Constraints & Limitations
*   **Rate Limits:** Up to 20 API calls per minute.
*   **Data Volume:** Up to 1,000 completed tasks can be retrieved per API call.
*   **Retention Period:** Tasks remain on the list for a maximum of 3 days after completion; uncollected tasks are automatically removed after this period.

#### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | array | Contains the list of completed tasks. |
| `tasks[].id` | string (UUID) | Unique identifier for the completed task. |
| `tasks[].result[].id` | string (UUID) | Unique identifier of the completed task's results, used to download actual data. |
| `tasks[].result[].target` | string | Target website domain specified when the task was initially set. |
| `tasks[].result[].tag` | string | User-defined custom identifier assigned to the task. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
