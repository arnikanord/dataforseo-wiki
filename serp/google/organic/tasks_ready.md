---
type: API Endpoint
title: Serp - Google - Organic - Tasks ready
description: Documentation for Serp - Google - Organic - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/organic/tasks_ready
tags: [serp, google, organic, tasks_ready]
timestamp: 2026-07-05T17:12:36.120Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed, uncollected SERP API tasks that were processed without a `postback_url` (or where the postback delivery failed). It allows users to obtain task UUIDs so they can subsequently fetch the corresponding results using the Task GET endpoint.

---

### Important Parameters

* **`$se`** *(string, path property)*: The specific search engine name (e.g., `google`) used to filter the list of completed tasks.
* **`id`** *(string, response body)*: The unique task identifier in UUID format returned in the results array to be collected.
* **`tag`** *(string, response body)*: A user-defined match key associated with the task when it was created.

---

### Constraints

* **Rate Limits:** Up to **20 API calls per minute**.
* **Task Retention:** Completed tasks are only retained and returned within **3 days** of completion, and they are immediately removed from the list once successfully collected.
* **Data Volume:** Retrieves up to **1000 tasks** completed within the previous three days per API call. 
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback attempt failed (returning HTTP status codes outside the `200-300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [live · regular](live/regular.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
