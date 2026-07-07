---
type: API Endpoint
title: Serp - Google - Local finder - Tasks ready
description: Documentation for Serp - Google - Local finder - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/local_finder/tasks_ready
tags: [serp, google, local_finder, tasks_ready]
timestamp: 2026-07-05T17:18:18.925Z
---
<!-- AUTO:breadcrumbs -->
Up: [local finder overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed, uncollected Google Local Finder SERP tasks (or tasks for other specified search engines) that were submitted without a `postback_url`. It allows users utilizing the Standard method to gather task IDs so they can subsequently fetch the results using the 'Task GET' endpoint.

### Important Parameters

* **`$se`** (Path Parameter, Optional): The search engine name (e.g., `google`) to filter the list of completed tasks.
* **`id`** (Response, String/UUID): The unique identifier of the completed task needed to retrieve the final results.
* **`result_count`** (Response, Integer): The number of elements available in the task's result array.

### Constraints & Rate Limits

* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Task Lifespan:** Tasks remain on the list for a maximum of **3 days** (72 hours) after completion; already collected tasks are dynamically removed.
* **Pagination/Queue Limits:** Each API call returns up to **1,000 tasks** completed within the previous three days.
* **Postback Exclusion:** If a task was created with a `postback_url`, it will not appear in this list unless the postback request to your server failed (returning HTTP codes outside the `200-300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
