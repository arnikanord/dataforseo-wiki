---
type: API Endpoint
title: App data - Apple - App reviews - Tasks ready
description: Documentation for App data - Apple - App reviews - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/apple/app_reviews/tasks_ready
tags: [app_data, apple, app_reviews, tasks_ready]
timestamp: 2026-07-05T19:17:55.912Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** API endpoint retrieves a list of completed Apple App reviews and App Data tasks that have not yet been collected. It is designed for standard integration methods that do not use postbacks, enabling users to fetch task IDs and then retrieve the final results using individual "GET" task endpoints.

### Key Constraints

*   **Rate Limits:** Up to 20 API calls per minute.
*   **Result Limits:** Retrieves up to 1,000 completed tasks per API call.
*   **Data Retention:** Tasks remain available in the queue for a maximum of 3 days (72 hours) after completion before expiration.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback request to your server fails (returning an HTTP status code outside of the `200` to `300` range).

### Important Response Parameters

*   **`tasks_count`** *(integer)*: The total number of tasks returned in the payload.
*   **`tasks`** *(array)*: Array containing metadata for each completed task.
    *   **`id`** *(string)*: Unique task identifier formatted as a UUID.
    *   **`result.endpoint_advanced`** *(string)*: The specific URL endpoint path used to retrieve the detailed results of the finished task.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
