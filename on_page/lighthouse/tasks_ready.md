---
type: API Endpoint
title: On page - Lighthouse - Tasks ready
description: Documentation for On page - Lighthouse - Tasks ready
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/tasks_ready
tags: [on_page, lighthouse, tasks_ready]
timestamp: 2026-07-05T18:51:55.618Z
---
<!-- AUTO:breadcrumbs -->
Up: [lighthouse overview](overview.md) · [on page overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed OnPage Lighthouse tasks that have not yet been collected. It is designed for workflows using the Standard method without a `postback_url`, returning metadata and unique IDs that can be used to pull results.

---

### API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/on_page/lighthouse/tasks_ready`
* **Authentication:** Basic Auth (using your DataForSEO credentials)

---

### Constraints & Limitations
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Task Lifespan:** Tasks remain available in the list for a maximum of **3 days (72 hours)** after completion, or until they are collected.
* **Volume Limits:** Each API response can return up to **1,000 completed tasks** executed within the previous three days.
* **Callback Restriction:** If a `postback_url` was specified during task creation, the task will **not** appear on this list unless your server's response to the postback returned a status code outside the stable $200$–$300$ HTTP range.

---

### Important Output Parameters

The API returns a JSON object containing a `tasks` array. Key fields within this structure include:

| Output Field | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | The total number of tasks returned in the response array. |
| `tasks` | array | Contains objects representing metadata of the completed tasks. |
| `tasks[].id` | string | Unique task identifier in UUID format used to retrieve the final task payload. |
| `tasks[].result[].id` | string | Unique result identifier linked to the completed task. |
| `tasks[].result[].tag` | string | The user-defined custom identifier specified during task creation. |
| `tasks[].result[].endpoint_json` | string | The specific endpoint URL to call for collecting the detailed JSON audit results for this task. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · json](live/json.md)
- [task get · json](task_get/json.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
