---
type: Concept
title: App data - Apple - App reviews - Task get - Advanced
description: Documentation for App data - Apple - App reviews - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/apple/app_reviews/task_get/advanced
tags: [app_data, apple, app_reviews, task_get, advanced]
timestamp: 2026-07-05T19:18:06.816Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves comprehensive user feedback data for specific iOS applications listed on the Apple App Store, using a unique task identifier from a previously set task. The returned results include detailed review criteria such as star ratings, review content, publication dates, and reviewer profile information based on your specified location and language.

---

### Important Request Parameters

| Parameter | Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `id` | String | **Required** (Path parameter) | A unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format. Must be requested within 30 days of task creation. |

---

### Important Response Parameters & Constraints

| Field | Type | Description / Constraints |
| :--- | :--- | :--- |
| `tasks.result.app_id` | String | The unique application ID extracted from the initial POST task. |
| `tasks.result.rating.value` | Float | The average overall rating score of the application based on all reviews. |
| `tasks.result.items` | Array | Array containing the individual review objects (`"type": "app_store_reviews_search"`). |
| `tasks.result.items[].rating.value` | Float | The specific rating score submitted by the reviewer (usually on a scale of 1 to 5). |
| `tasks.result.items[].timestamp` | String | Date and time when the review was published, formatted in UTC (`yyyy-mm-dd hh-mm-ss +00:00`). |

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
