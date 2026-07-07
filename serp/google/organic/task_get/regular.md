---
type: Concept
title: Serp - Google - Organic - Task get - Regular
description: Documentation for Serp - Google - Organic - Task get - Regular
resource: https://docs.dataforseo.com/v3/serp/google/organic/task_get/regular
tags: [serp, google, organic, task_get, regular]
timestamp: 2026-07-05T17:13:10.620Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves regular Google Organic Search Engine Results Page (SERP) data using a unique task identifier. Task results are stored and can be accessed for free at any time within 30 days of the task creation.

### Endpoint
`GET https://api.dataforseo.com/v3/serp/google/organic/task_get/regular/$id`

### Important Parameters
* **`id`** *(path parameter, string, required)*: The unique task identifier in UUID format generated upon posting the task.

### Constraints & Important Fields
* **Data Retention**: Task results are accessible only within **30 days** of task creation.
* **Result Limits**: The regular endpoint yields data only for `organic`, `paid`, and `featured_snippet` item types; other advanced SERP feature items found in the `item_types` array require the *Google Organic Advanced SERP* endpoint.
* **Sandbox Testing**: A free, non-billable test endpoint is available using the dummy UUID `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · advanced](advanced.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
