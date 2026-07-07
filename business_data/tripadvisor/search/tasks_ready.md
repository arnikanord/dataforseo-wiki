---
type: API Endpoint
title: Business data - Tripadvisor - Search - Tasks ready
description: Documentation for Business data - Tripadvisor - Search - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/search/tasks_ready
tags: [business_data, tripadvisor, search, tasks_ready]
timestamp: 2026-07-05T19:30:38.215Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed TripAdvisor search tasks that have not yet been collected. It is designed as an alternative to using postback URLs, allowing users to fetch available task IDs and subsequently pull the results using the 'Task GET' endpoint.

### Constraints & Rate Limits
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Task Storage & Expiry:** Tasks are kept in the queue for a maximum of **3 days** after completion. Once collected, they are removed from the list.
* **Pagination & Volume:** Returns up to **1,000 tasks** completed within the previous 3 days per API call. 
* **Postback Exclusion:** If `postback_url` was specified, the task will not appear in this list unless the callback request to your server failed (returned a status code outside the `200–300` range).

### Key Response Fields
* **`id`** *(string, UUID)*: The unique identifier of the completed task.
* **`se`** *(string)*: The search engine specified when setting up the task (e.g., `tripadvisor`).
* **`endpoint`** *(string)*: The API URL path used for collecting the final results of the task.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
