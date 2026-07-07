---
type: API Endpoint
title: Keywords data - Bing - Search volume history - Tasks ready
description: Documentation for Keywords data - Bing - Search volume history - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume_history/tasks_ready
tags: [keywords_data, bing, search_volume_history, tasks_ready]
timestamp: 2026-07-05T18:17:26.507Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected tasks for Bing Search Volume History that did not use a `postback_url` (or where the postback delivery failed). It provides the unique task IDs needed to subsequently fetch the actual search volume results using the Task GET endpoint.

### Method and Endpoint
* **HTTP Method:** `GET` (Also accepts `POST` as shown in code examples)
* **Endpoint:** `https://api.dataforseo.com/v3/keywords_data/bing/search_volume_history/tasks_ready`

### Constraints & Rate Limits
* **Rate Limits:** Maximum of 20 API calls per minute.
* **Volume Limits:** Returns up to 1000 completed tasks per API call.
* **Data Retention:** Tasks are only available on this list for up to three days after completion, after which they are removed.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless your server's postback response returns an HTTP status code outside the `200-300` range.

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | The total number of tasks returned in the response array. |
| `tasks` | array | Array containing the details of the ready tasks. |
| `tasks.id` | string (UUID) | The unique identifier of the ready task, used to collect the final results. |
| `tasks.result.endpoint` | string | The specific API path/URL used to retrieve the completed data for the given task. |

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
