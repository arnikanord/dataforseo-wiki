---
type: Concept
title: App data - Google - App list - Task get - Advanced
description: Documentation for App data - Google - App list - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/google/app_list/task_get/advanced
tags: [app_data, google, app_list, task_get, advanced]
timestamp: 2026-07-05T19:12:15.121Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of published Google Play applications from top charts based on a previously set task ID. It returns detailed application data, including ratings, prices, ranks, and developer credentials, emulating precise location and language settings.

---

### Method and Endpoint
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/app_data/google/app_list/task_get/advanced/$id`
*   **Sandbox URL:** `https://sandbox.dataforseo.com/v3/app_data/google/app_list/task_get/advanced/00000000-0000-0000-0000-000000000000`

---

### Important Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :---: | :--- |
| **`id`** | string | Yes | The unique task identifier in [UUID format](https://en.wikipedia.org/wiki/Universally_unique_identifier). Must be requested within **30 days** of task creation. |

---

### Key Constraints and Rules
*   **Data Retention:** Result data is available for free retrieval for **30 days** after setting the task.
*   **No Personalization:** The system ignores browser history, user preferences, and personalized search factors when emulating the search.
*   **Sandbox Mode:** Sandbox execution is free of charge and returns dummy data using a generic zeroed UUID.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
