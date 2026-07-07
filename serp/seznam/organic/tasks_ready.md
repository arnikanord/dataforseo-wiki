---
type: API Endpoint
title: Serp - Seznam - Organic - Tasks ready
description: Documentation for Serp - Seznam - Organic - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/seznam/organic/tasks_ready
tags: [serp, seznam, organic, tasks_ready]
timestamp: 2026-07-05T17:54:30.621Z
---
<!-- AUTO:breadcrumbs -->
Up: [seznam overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** API endpoint retrieves a list of completed task IDs that have not been collected yet. It is designed for standard integration workflows that do not use postbacks to monitor task statuses.

---

### Important Parameters

* **`$se`** *(URL Path Parameter, Optional)*: Allows filtering the completed tasks list by a specific search engine (e.g., `seznam`).
* **`id`** *(string, UUID)*: The unique identifier of the completed task returned in the results array, used to fetch the actual SERP data.
* **`endpoint_regular` / `endpoint_advanced` / `endpoint_html`** *(string)*: Specific API URLs designated to download the final results based on the task type.

---

### Constraints

* **Rate Limit:** Up to **20 API calls per minute**.
* **Result Limit:** Returns a maximum of **1000 tasks** per request.
* **Data Retention:** Tasks remain on the list for up to **3 days** after completion until collected.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the callback attempt to your server failed.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
