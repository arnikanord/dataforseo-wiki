---
type: API Endpoint
title: Keywords data - Bing - Keyword performance - Tasks ready
description: Documentation for Keywords data - Bing - Keyword performance - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_performance/tasks_ready
tags: [keywords_data, bing, keyword_performance, tasks_ready]
timestamp: 2026-07-05T18:20:04.514Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Bing Keyword Performance Completed Tasks API

### Description
This endpoint retrieves a list of completed, uncollected tasks submitted via the Standard method without a `postback_url`. It allows users to obtain task UUIDs so they can subsequently fetch results using the corresponding "Task GET" API endpoint.

### API Information
* **HTTP Method:** `GET`
* **Endpoint URL:** `https://api.dataforseo.com/v3/keywords_data/bing/keyword_performance/tasks_ready`
* **Authentication:** HTTP Basic Authentication (using API credentials)

### Constraints & Rate Limits
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Task Limit:** Returns up to **1000 tasks** completed within the previous **three days** per single API call.
* **Storage Limit:** Completed tasks are deleted from the system and not returned if they are either collected or not retrieved **within 3 days** after completion.
* **Postback Exclusion:** If a task was sent with a `postback_url`, it will not appear on this list unless your server's postback response failed (returned an HTTP status code outside the 200–300 range).

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | The number of tasks returned in the payload. |
| `tasks` | array | Contains detailed information for each completed task. |
| `tasks[].id` | string (UUID) | The unique identifier of the task used to fetch results. |
| `tasks[].result[].endpoint` | string | The specific endpoint path to use for collecting the results of the completed task. |

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
