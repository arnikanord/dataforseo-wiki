---
type: Concept
title: App data - Google - App searches - Task get - Html
description: Documentation for App data - Google - App searches - Task get - Html
resource: https://docs.dataforseo.com/v3/app_data/google/app_searches/task_get/html
tags: [app_data, google, app_searches, task_get, html]
timestamp: 2026-07-05T19:11:26.112Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the raw HTML results of a Google App Search task by its unique task ID. You are billed only when posting the task, and the HTML output can be retrieved for free within 7 days of completion.

### API Endpoint
**GET** `https://api.dataforseo.com/v3/app_data/google/app_searches/task_get/html/$id`

---

### Path Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `id` | string | Yes | The unique task identifier in **UUID** format. |

---

### Important Response Fields

| Field path | Type | Description |
| :--- | :--- | :--- |
| `tasks[].id` | string | Unique task identifier formatted as a UUID. |
| `tasks[].status_code` | integer | Status code of the task (range: `10000` to `60000`). |
| `tasks[].result[].items[].html` | string | The scanned raw HTML page content. |
| `tasks[].result[].items[].page` | integer | Serial number of the returned HTML search page. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
