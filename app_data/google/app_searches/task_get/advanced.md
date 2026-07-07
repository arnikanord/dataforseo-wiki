---
type: Concept
title: App data - Google - App searches - Task get - Advanced
description: Documentation for App data - Google - App searches - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/google/app_searches/task_get/advanced
tags: [app_data, google, app_searches, task_get, advanced]
timestamp: 2026-07-05T19:11:10.610Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves organic search result listings for mobile applications ranking on Google Play based on a previously set task keyword, language, and location. It provides comprehensive metadata for each returned app, including app IDs, URLs, ratings, pricing, and developer details.

### Important Parameters

#### Request Parameters
*   **`id`** (string, required): A unique task identifier in UUID format obtained when setting up the task.

#### Key Response Parameters
*   **`tasks.result.items`** (array): List of found applications matching the search criteria.
    *   **`app_id`** (string): The unique identifier of the returned mobile application.
    *   **`title`** (string): The name of the application.
    *   **`rating`** (object): The average user rating and max possible rating values.
    *   **`price`** (object): Contains numeric pricing fields (`current`, `regular`) and the associated `currency` ISO code.
    *   **`developer`** (string): The registered name of the app developer.

### Constraints
*   **Task Validity:** Task results are only stored and accessible for up to **30 days** after the task is initially created.
*   **Method Support:** Only HTTP `GET` requests are supported for retrieving results.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
