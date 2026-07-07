---
type: API Endpoint
title: App data - Google - App list - Tasks ready
description: Documentation for App data - Google - App list - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/google/app_list/tasks_ready
tags: [app_data, google, app_list, tasks_ready]
timestamp: 2026-07-05T19:11:54.911Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description

The **Get Google App List Completed Tasks** endpoint retrieves a list of completed, uncollected task IDs for the Google App List service. It is designed for workflows using the Standard method without a `postback_url` to identify which task results are ready to be retrieved.

---

### Important Constraints
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Data Retention:** Tasks are kept in the queue for **3 days** after completion. Completed tasks are permanently removed from the list once they are collected or after the 3-day window expires.
* **Retrieve Limits:** Each API call can return up to **1,000 completed tasks** from the previous three days.
* **Postback Exclusion:** If a task was created with a `postback_url`, it will not appear in this list unless the postback request to your server failed (returning HTTP codes outside the `200-300` range).

---

### Key Parameters

#### Request (GET)
This endpoint does not require body parameters. You can query the generic path or target specific search engines:

| Parameter | Type | Position | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| **`$se`** | string | Path | Optional | Specifies the search engine name (e.g., `google`). |

#### Response (JSON)
The response contains an array of tasks and metadata. The most important fields are:

| Field name | Type | Description |
| :--- | :--- | :--- |
| **`tasks_count`** | integer | Number of tasks returned in the response array. |
| **`tasks.result.id`** | string (UUID) | The unique task identifier needed to fetch the final results via GET endpoints. |
| **`tasks.result.endpoint_advanced`** | string | The specific URL path to use to collect the results for this task. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
