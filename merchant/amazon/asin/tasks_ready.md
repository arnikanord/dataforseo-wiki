---
type: API Endpoint
title: Merchant - Amazon - Asin - Tasks ready
description: Documentation for Merchant - Amazon - Asin - Tasks ready
resource: https://docs.dataforseo.com/v3/merchant/amazon/asin/tasks_ready
tags: [merchant, amazon, asin, tasks_ready]
timestamp: 2026-07-05T19:01:46.111Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed Amazon ASIN tasks that have not yet been collected. It is designed for standard integration methods that do not use postbacks/pingbacks, allowing users to obtain task UUIDs and then fetch the actual results using the corresponding GET endpoints.

---

### Important Constraints
* **Rate Limits:** Up to 20 API calls per minute.
* **Volume/Capacity:** Each API call returns up to 1,000 tasks completed within the past 3 days (after 3 days, uncollected tasks are deleted).
* **High-Volume Exclusion:** Not recommended for users retrieving >1,000 tasks per minute (pingbacks/postbacks should be used instead).
* **Postback Conflict:** Tasks created with a `postback_url` will not appear in this list unless the postback attempt to the specified server failed.

---

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | Integer | The number of completed tasks returned in the payload. |
| `tasks` | Array | Array of objects representing each completed task, containing status and execution costs. |
| `tasks[].result[].id` | String | The unique task identifier (UUID) required to retrieve the specific task results. |
| `tasks[].result[].endpoint_advanced` | String | The specific API URL used to collect the results of an Amazon ASIN Advanced task. |
| `tasks[].result[].endpoint_html` | String | The specific API URL used to collect the results of an Amazon ASIN HTML task. |

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
