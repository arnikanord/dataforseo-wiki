---
type: Concept
title: App data - Apple - App searches - Task get - Advanced
description: Documentation for App data - Apple - App searches - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/apple/app_searches/task_get/advanced
tags: [app_data, apple, app_searches, task_get, advanced]
timestamp: 2026-07-05T19:15:55.110Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves organic search result listings from the Apple App Store based on a previously set task ID. It provides comprehensive data for each ranking app, including its App Store ID, title, reviews count, rating details, price range, and position.

### Extraction of Important Parameters

#### Path Parameters
*   **`id`** *(string, required)*: The unique task identifier in UUID format returned during task creation.

### Constraints & Rules
*   **Time Limit**: The results of the task must be requested within **30 days** of task creation, after which the ID expires.
*   **Billing**: The account is billed only when creating/setting the task; retrieving the results via this `GET` endpoint is free.
*   **Data Structure**: Output is wrapped in a standard `tasks` list within a JSON object. All returned applications will feature the type `"app_store_search_organic"`.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
