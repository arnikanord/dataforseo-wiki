---
type: API Endpoint
title: Keywords data - Bing - Search volume - Tasks ready
description: Documentation for Keywords data - Bing - Search volume - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume/tasks_ready
tags: [keywords_data, bing, search_volume, tasks_ready]
timestamp: 2026-07-05T18:15:55.713Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This GET endpoint retrieves a list of completed Bing Search Volume task IDs that have not yet been collected or sent via postback. Once retrieved, you can use these IDs to systematically fetch task results using the corresponding GET endpoint.

### Method and Endpoint
* **Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/keywords_data/bing/search_volume/tasks_ready`

### Constraints & Rate Limits
* **Rate Limit:** Up to **20 API calls per minute**.
* **Result Limit:** Each API call returns up to **1,000 tasks** completed within the previous **3 days**.
* **Data Persistence:** Tasks are automatically removed from the list once collected or after **3 days** from completion.
* **Postback Exclusion:** If a `postback_url` was specified, the task will only appear on this list if your postback server failed and returned an HTTP status code outside the `200`-`300` range.

### Key Output Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | The total number of tasks returned in the `tasks` array. |
| `tasks[].id` | string | Unique task identifier in UUID format. |
| `tasks[].result[].id` | string | Unique task identifier of the completed task. |
| `tasks[].result[].endpoint` | string | Target API endpoint for collecting the task's final results. |

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
