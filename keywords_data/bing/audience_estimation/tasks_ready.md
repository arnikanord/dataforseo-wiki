---
type: API Endpoint
title: Keywords data - Bing - Audience estimation - Tasks ready
description: Documentation for Keywords data - Bing - Audience estimation - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/bing/audience_estimation/tasks_ready
tags: [keywords_data, bing, audience_estimation, tasks_ready]
timestamp: 2026-07-05T18:22:46.617Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected tasks for Bing Ads Audience Estimation that were submitted without a `postback_url`. It allows users who leverage the Standard method to obtain unique task IDs needed to collect actual results via the 'Task GET' endpoint.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/bing/audience_estimation/tasks_ready`

### Important Constraints
*   **Rate Limits:** Up to 20 API calls per minute.
*   **Retention Period:** Completed tasks remain on the list for a maximum of 3 days (72 hours) until they are collected.
*   **Results Limit:** Returns up to 1,000 completed tasks per API call.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback attempt to your server failed (returned HTTP status codes `< 200` or `> 300`).

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | Integer | The number of tasks returned in the payload. |
| `tasks` | Array | Array of objects containing metadata about individual completed tasks. |
| `tasks.id` | String (UUID) | Unique identifier of the completed task. |
| `tasks.result.endpoint` | String | The specific endpoint URL to use for collecting the results of the task. |

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
