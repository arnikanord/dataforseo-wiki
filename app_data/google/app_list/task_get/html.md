---
type: Concept
title: App data - Google - App list - Task get - Html
description: Documentation for App data - Google - App list - Task get - Html
resource: https://docs.dataforseo.com/v3/app_data/google/app_list/task_get/html
tags: [app_data, google, app_list, task_get, html]
timestamp: 2026-07-05T19:12:25.921Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the raw HTML page results of a completed Google App List extraction task. Results are only charged upon initial task creation and remain available for free download within 7 days of completion.

### API Endpoint
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/app_data/google/app_list/task_get/html/$id`

---

### Path Parameters

| Parameter | Type | Required | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | **Yes** | Must be a unique UUID format. | The system task identifier returned during the initiation POST request. |

---

### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | array | Contains the execution details, status codes, and result metadata for the tasks. |
| `tasks[].result` | array | Contains parameters from the original POST request alongside the returned scraper payload. |
| `tasks[].result[].items` | array | Contains the serialized list of retrieved HTML pages. |
| `tasks[].result[].items[].html` | string | The raw HTML markup of the scraped Google Play Store App List page. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
