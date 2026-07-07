---
type: API Endpoint
title: Serp - Naver - Organic - Tasks ready
description: Documentation for Serp - Naver - Organic - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/naver/organic/tasks_ready
tags: [serp, naver, organic, tasks_ready]
timestamp: 2026-07-05T17:56:06.116Z
---
<!-- AUTO:breadcrumbs -->
Up: [naver overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** API endpoint retrieves a list of completed task IDs that have not yet been collected, primarily used when tasks are submitted without a `postback_url`. Once these IDs are retrieved, the full results can be collected using the corresponding Task GET endpoint.

### Endpoints

* **Naver Organic Specific:** `GET https://api.dataforseo.com/v3/serp/naver/organic/tasks_ready`
* **Custom Search Engine Custom Type:** `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready` *(e.g., replaces `$se` with a search engine name)*
* **General SERP API Tasks:** `GET https://api.dataforseo.com/v3/serp/tasks_ready`

### Important Parameters & Response Fields

#### Key Request Headers
* **`Authorization`**: Required (Basic Auth using your DataForSEO credentials).
* **`Content-Type`**: `application/json`

#### Key Response Fields
* **`tasks` (array)**: Contains metadata about the ready tasks.
  * **`result` (array)**: Details the completed task metadata.
    * **`id` (string/UUID)**: The unique identifier of the completed task needed to retrieve the results.
    * **`endpoint_regular` / `endpoint_advanced` / `endpoint_html` (string)**: Specific API URLs designated to download the completed task results.

### Constraints

* **Rate Limits:** Up to **20 API calls per minute**.
* **Task Limit:** Each API call returns up to **1,000 tasks** completed within the previous 3 days.
* **Expiration:** Tasks expire and are permanently removed from the ready queue **3 days (72 hours)** after completion if they are not collected.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the callback operation to your server fails (returning an HTTP status code `< 200` or `> 300`).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
