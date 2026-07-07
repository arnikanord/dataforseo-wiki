---
type: Concept
title: Serp - Google - Local finder - Task get - Advanced
description: Documentation for Serp - Google - Local finder - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/local_finder/task_get/advanced
tags: [serp, google, local_finder, task_get, advanced]
timestamp: 2026-07-05T17:18:25.119Z
---
<!-- AUTO:breadcrumbs -->
Up: [local finder overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves advanced Search Engine Results Page (SERP) data for Google Local Finder using a previously generated unique task identifier. The response provides structured data about local businesses, including ratings, categories, coordinates, and Google client IDs (`cid`).

---

### Important Parameters & Constraints

#### Request Parameters
*   **`id`** (string, Required): The unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format. The task results can be requested for free within **30 days** after posting the task.

#### Response Fields & Data Constraints
*   **`cid`** (string): A unique Google-defined client ID for local establishments, which is compatible with the Google Reviews API.
*   **`is_paid`** (boolean): Indicates whether a particular local search result is a paid advertisement.
*   **`status_code`** (integer): Returns structured API status codes ranging from `10000` to `60000`. 
*   **`rating`** (object): Contains numeric fields, including the `value` (float) and `votes_count` (integer) for user reviews.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
