---
type: API Endpoint
title: Serp - Google - Finance explore - Tasks ready
description: Documentation for Serp - Google - Finance explore - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/finance_explore/tasks_ready
tags: [serp, google, finance_explore, tasks_ready]
timestamp: 2026-07-05T17:34:46.117Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance explore overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Tasks Ready endpoint retrieves a list of completed, uncollected SERP API task IDs that were submitted without a `postback_url` (or where the postback failed). Once these IDs are retrieved, you can use the corresponding "Task GET" endpoints to collect your completed search results.

### Endpoint Paths
* **Search Engine Specific:** `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready`
* **Google Finance Explore:** `GET https://api.dataforseo.com/v3/serp/google/finance_explore/tasks_ready`
* **Global SERP:** `GET https://api.dataforseo.com/v3/serp/tasks_ready`

### Important Parameters & Response Fields
* **`$se` (Path Parameter):** The target search engine name (e.g., `google`).
* **`id` (Response UUID):** The unique identifier representing the completed task.
* **`endpoint_regular` / `advanced` / `html` (Response URLs):** The target endpoints to call for obtaining the final structured data results.

### Constraints & Limitations
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Capacity:** Retrieves up to **1000 tasks** completed within the last **3 days** per API call.
* **Retention Policy:** Tasks that are not collected within **3 days** of completion are automatically purged from the list.
* **Exclusion:** Tasks with a successfully delivered `postback_url` will not appear in this list.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
