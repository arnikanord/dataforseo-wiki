---
type: API Endpoint
title: Serp - Google - Dataset search - Tasks ready
description: Documentation for Serp - Google - Dataset search - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/dataset_search/tasks_ready
tags: [serp, google, dataset_search, tasks_ready]
timestamp: 2026-07-05T17:29:10.734Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset search overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** API endpoint retrieves a list of completed, uncollected Google Dataset Search tasks that were submitted without a `postback_url`. This allows users to obtain unique task IDs (UUIDs) which can subsequently be used to fetch the actual SERP results via the 'Task GET' endpoint.

### Important Parameters

The API uses standard Basic Authentication and supports the following `GET` endpoints:
* **Specific Engine & Search Type:** `https://api.dataforseo.com/v3/serp/google/dataset_search/tasks_ready`
* **Dynamic Search Engine (Replace `$se`):** `https://api.dataforseo.com/v3/serp/$se/tasks_ready`
* **General SERP Tasks:** `https://api.dataforseo.com/v3/serp/tasks_ready`

### Constraints

* **Rate Limit:** Maximum of **20 API calls per minute**.
* **Task Limit:** Returns up to **1000 tasks** completed within the previous **3 days** per call. 
* **Data Retention:** Tasks expire and are permanently removed from the list **3 days** after completion if they are not collected.
* **Exclusions:** Tasks that specifies a `postback_url` will not appear in this list unless the callback request to the user's server fails (returns a status code outside the HTTP `200-300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
