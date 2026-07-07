---
type: Concept
title: App data - Apple - App list - Task get - Advanced
description: Documentation for App data - Apple - App list - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/apple/app_list/task_get/advanced
tags: [app_data, apple, app_list, task_get, advanced]
timestamp: 2026-07-05T19:16:35.811Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves details and results of a completed task that lists application charts from the Apple App Store, filtered by the parameters set during task creation. The retrieved structured JSON dataset includes comprehensive app metadata such as app IDs, titles, rankings, categories, pricing, and user ratings.

---

### Request Endpoint & Method
* **Method:** `GET`
* **Path:** `https://api.dataforseo.com/v3/app_data/apple/app_list/task_get/advanced/$id`

---

### Important Parameters

#### Path Parameter
* **`id`** *(string, Required)*: A unique task identifier in UUID format received when submitting the initial POST request.

---

### Constraints & Limitations
* **Access Lifetime:** The `id` is valid for retrieving task results for up to **30 days** after task creation.
* **Sandbox Testing:** Free testing with dummy data is available via the sandbox endpoint using the UUID `00000000-0000-0000-0000-000000000000`.
* **Cost Structure:** Credits are deducted only when setting up the task; retrieving the results within the 30-day window is free.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
