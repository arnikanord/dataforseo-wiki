---
type: API Endpoint
title: Business data - Google - My business updates - Tasks ready
description: Documentation for Business data - Google - My business updates - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/google/my_business_updates/tasks_ready
tags: [business_data, google, my_business_updates, tasks_ready]
timestamp: 2026-07-05T19:22:06.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed task IDs for Google My Business Updates that have not yet been collected or returned via postbacks. It allows you to identify which task results are ready to be fetched using the task collection GET endpoint.

### Endpoints
*   **Google My Business Updates Specific:** 
    `GET https://api.dataforseo.com/v3/business_data/google/my_business_updates/tasks_ready`
*   **Search Engine Wildcard:**  
    `GET https://api.dataforseo.com/v3/business_data/$se/tasks_ready`
*   **Global Business Data Tasks:**  
    `GET https://api.dataforseo.com/v3/business_data/tasks_ready`

### Constraints & Rate Limits
*   **Rate Limit:** Up to 20 API calls per minute.
*   **Payload Limit:** Returns up to 1,000 completed tasks per API call.
*   **Data Retention:** Tasks remain on the list for a maximum of 3 days (72 hours) after completion; they are removed once collected.
*   **Postback Exclusion:** If a `postback_url` was specified in the task creation, the task will not appear in this list unless the postback attempt to your server failed (returned an HTTP status outside the `200`–`300` range).

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | Number of task objects returned in the current response. |
| `tasks` | array | Array containing the detailed information for each ready task. |
| `tasks[].id` | string (UUID) | The unique identifier of the completed task. |
| `tasks[].result[].endpoint` | string | The specific API URL used to collect the final results of the task. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
