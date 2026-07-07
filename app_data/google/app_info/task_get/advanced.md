---
type: Concept
title: App data - Google - App info - Task get - Advanced
description: Documentation for App data - Google - App info - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/google/app_info/task_get/advanced
tags: [app_data, google, app_info, task_get, advanced]
timestamp: 2026-07-05T19:13:06.016Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves detailed technical, metadata, and performance information for a specified Google Play mobile application using a unique task identifier. It returns comprehensive details including ratings, reviews, developer resources, installs, pricing, and category rankings based on the original task parameters.

---

### Important Parameters

*   **`id`** *(path parameter, string, required)*: The unique task identifier in UUID format returned when the task was initially set.
*   **`app_id`** *(response item, string)*: The unique package identifier for the mobile application on Google Play.
*   **`se_domain`** *(response item, string)*: The specific Google search engine domain used to retrieve the app data.

---

### Constraints

*   **Task Availability**: Calculated results can only be requested and retrieved for free within **30 days** of initial task creation.
*   **Format restriction**: The `id` parameter must strictly match the unique **UUID format** generated during the POST task setup.
*   **Rating Scale**: The maximum scale for the extracted app rating value is restricted and defined by the `rating_max` field (typically `Max5` with a limit of 5).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
