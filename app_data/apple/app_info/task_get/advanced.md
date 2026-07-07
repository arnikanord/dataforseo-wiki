---
type: Concept
title: App data - Apple - App info - Task get - Advanced
description: Documentation for App data - Apple - App info - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/apple/app_info/task_get/advanced
tags: [app_data, apple, app_info, task_get, advanced]
timestamp: 2026-07-05T19:17:25.613Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Apple App Info Results API (v3)

This endpoint retrieves comprehensive structured data for a specific Apple App Store application using a previously generated task identifier. The response contains rich application details—including ratings, description, pricing, developer info, and version history—that match live search results at the time of task creation.

## Endpoint Information
- **Protocol & Method:** `GET`
- **Sandbox URL:** `https://sandbox.dataforseo.com/v3/app_data/apple/app_info/task_get/advanced/00000000-0000-0000-0000-000000000000`
- **Production URL:** `https://api.dataforseo.com/v3/app_data/apple/app_info/task_get/advanced/$id`

## Key Parameters & Constraints

### Path Parameters
* **`id`** *(string, Required)*: A unique task identifier generated in our system, formatted as a standard [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) (e.g., `04011058-0696-0199-0000-2196151a15cb`).

### Key Response Fields
* **`tasks_count` / `tasks_error`** *(integer)*: Identifies total processed and failed tasks in the payload.
* **`result[].items`** *(array)*: Contains the fetched application details.
  * **`app_id`** *(string)*: Unique identifier of the mobile application on the Apple App Store.
  * **`title` / `description` / `url`** *(string)*: Core app metadata, store URL, and description text.
  * **`rating.value`** *(float)*: AppStore rating, capped at `rating.rating_max` (typically 5).
  * **`price.current`** *(float)*: Current listing price in the native currency specified by `price.currency`.
  * **`is_free`** *(boolean)*: Helper flag indicating if the application is free to download.
  * **`released_date`** *(deprecated)*: This legacy field is deprecated and will always return `null`.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
