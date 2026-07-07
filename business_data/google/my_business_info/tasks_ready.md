---
type: API Endpoint
title: Business data - Google - My business info - Tasks ready
description: Documentation for Business data - Google - My business info - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/google/my_business_info/tasks_ready
tags: [business_data, google, my_business_info, tasks_ready]
timestamp: 2026-07-05T19:20:45.924Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **'Tasks Ready'** endpoint retrieves a list of completed, uncollected tasks and their unique task identifiers (IDs) for Google My Business Info. Once task IDs are successfully retrieved, you can use the 'Task GET' endpoint to collect the corresponding results.

### Endpoint URLs
*   **Google My Business Info Specific:** `GET https://api.dataforseo.com/v3/business_data/google/my_business_info/tasks_ready`
*   **Search Engine Parameterized:** `GET https://api.dataforseo.com/v3/business_data/$se/tasks_ready` (e.g., replace `$se` with `google`)
*   **Global Business Data Tasks:** `GET https://api.dataforseo.com/v3/business_data/tasks_ready`

### Important Constraints
*   **Rate Limits:** Users are restricted to a maximum of **20 API calls per minute**.
*   **Capacity Limit:** Each API call can retrieve up to **1,000 tasks** completed within the previous **3 days**.
*   **Retention Period:** Tasks are removed from the list once collected or after **3 days** of completion if they remain uncollected.
*   **Postback Exclusion:** If a `postback_url` was specified, tasks will not appear in this list unless the postback attempt to your server failed (returning an HTTP status code outside of the `200-300` range).
*   **High-Volume Restriction:** Due to a minor update delay in the queue architecture, users requiring more than **1,000 tasks per minute** are advised to use pingbacks/postbacks instead.

### Key Response Parameters
*   **`tasks_count`** *(integer)*: The total number of tasks returned in the response array.
*   **`tasks`** *(array)*: Contains individual task objects including:
    *   **`id`** *(string)*: The unique task identifier in UUID format used for collecting results.
    *   **`result`** *(array)*: Array containing metadata of the completed task:
        *   **`id`** *(string)*: Unique identifier of the completed task.
        *   **`endpoint`** *(string)*: The specific URL endpoint required to collect the task data.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
