---
type: API Endpoint
title: Keywords data - Google ads - Ad traffic by keywords - Tasks ready
description: Documentation for Keywords data - Google ads - Ad traffic by keywords - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/ad_traffic_by_keywords/tasks_ready
tags: [keywords_data, google_ads, ad_traffic_by_keywords, tasks_ready]
timestamp: 2026-07-05T18:14:01.319Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Ad Traffic By Keywords Tasks Ready API

This endpoint retrieves a list of completed, uncollected task identifiers executed without a specified `postback_url`. It allows users who implement the Standard queueing method to obtain task IDs in order to fetch the final results using the 'Task GET' endpoint.

#### Important Constraints & Features
* **Rate Limits:** Up to **20 API calls per minute**.
* **Data Retention:** Tasks are kept in the pool for up to **3 days** (72 hours) after completion; once collected, they are removed from the list.
* **Volume Limits:** Each API call returns up to **1,000 tasks** completed within the previous 3 days. 
* **Postback Exceptions:** If a `postback_url` was specified, the task will only appear on this list if your server failed to receive the postback (returning an HTTP status code outside of the `200-300` range).
* **Cost:** Your account is not charged for calling this endpoint.

#### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `status_code` | integer | The overall request status code (20000 indicates success). |
| `tasks_count` | integer | The number of tasks returned in the payload. |
| `tasks` | array | Array containing the details of completed tasks. |
| `tasks.id` | string (UUID) | The unique task identifier used to fetch final results. |
| `tasks.result.endpoint` | string | The specific URL/endpoint path for collecting the results of the task. |

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
