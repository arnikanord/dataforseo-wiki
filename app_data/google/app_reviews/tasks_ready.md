---
type: API Endpoint
title: App data - Google - App reviews - Tasks ready
description: Documentation for App data - Google - App reviews - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/google/app_reviews/tasks_ready
tags: [app_data, google, app_reviews, tasks_ready]
timestamp: 2026-07-05T19:13:45.806Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** endpoint retrieves a list of completed, uncollected Google App Reviews tasks that were created without a `postback_url`. It allows users to obtain unique task IDs and URLs dynamically in order to retrieve the actual review data using subsequent GET requests.

### Key Constraints

*   **Rate Limits:** Maximum of **20 API calls per minute**.
*   **Data Retention:** Tasks are only kept on the list for **3 days (72 hours)** after completion, and are removed immediately once collected.
*   **Result Limits:** Each API call returns a maximum of **1,000 tasks** completed within the previous three days.
*   **Postback Limitation:** If a `postback_url` was defined when creating the task, it will not appear on this list unless your postback server failed (returned an HTTP status code outside of the `200-300` range).

### Important Parameters

#### Request (GET)
*   **Endpoint Options:**
    *   `https://api.dataforseo.com/v3/app_data/google/app_reviews/tasks_ready` (Specific Google App Reviews)
    *   `https://api.dataforseo.com/v3/app_data/$se/tasks_ready` (Specify search engine via `$se` wildcard)
    *   `https://api.dataforseo.com/v3/app_data/tasks_ready` (General App Data endpoint)
*   **Headers:**
    *   `Authorization`: Basic Authentication (`"login:password"` in Base64)
    *   `Content-Type`: `application/json`

#### Response (JSON)
*   **`tasks_count`** *(integer)*: Total number of tasks returned in the payload.
*   **`tasks.id`** *(string)*: Unique task identifier formatted as a UUID.
*   **`tasks.result.endpoint_advanced`** *(string)*: The dedicated URL used to fetch the detailed results for the completed App Reviews task.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
