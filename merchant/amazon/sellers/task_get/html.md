---
type: Concept
title: Merchant - Amazon - Sellers - Task get - Html
description: Documentation for Merchant - Amazon - Sellers - Task get - Html
resource: https://docs.dataforseo.com/v3/merchant/amazon/sellers/task_get/html
tags: [merchant, amazon, sellers, task_get, html]
timestamp: 2026-07-05T19:03:36.512Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves the raw HTML page results of an Amazon sellers search task from DataForSEO using its unique task identifier. It allows users to retrieve the HTML data for free within 7 days of posting the task.

### Endpoint Details
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/merchant/amazon/sellers/task_get/html/$id`

### Key Request Parameters & Constraints

| Parameter | Type | Required | Description | Constraints |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | Yes | Unique task identifier returned when the task was initially posted. | Must be in **UUID** format. Valid for **7 days** after task creation. |

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks[].id` | string | Unique task identifier in UUID format. |
| `tasks[].result[].items[].html` | string | The scanned raw HTML content of the Amazon sellers page. |
| `tasks[].result[].items[].page` | integer | Serial number of the returned HTML page. |

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
