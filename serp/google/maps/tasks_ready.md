---
type: API Endpoint
title: Serp - Google - Maps - Tasks ready
description: Documentation for Serp - Google - Maps - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/maps/tasks_ready
tags: [serp, google, maps, tasks_ready]
timestamp: 2026-07-05T17:16:56.054Z
---
<!-- AUTO:breadcrumbs -->
Up: [maps overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **"Tasks Ready"** endpoint retrieves a list of completed, uncollected Google Maps SERP task IDs generated using the Standard method without a `postback_url`. This allows users to obtain task identifiers and then fetch the actual results using the specific Task GET endpoint.

---

### Important Constraints
* **Rate Limits:** Up to 20 API calls per minute.
* **Volume Limits:** Returns up to 1,000 tasks processed within the previous 3 days per API call. 
* **Data Retention:** Tasks are removed from the list once collected or after 3 days have elapsed since completion.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the callback post to your server fails (returning an HTTP status code outside of `200-300`).

---

### Key Response Parameters

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | The total number of tasks returned in the payload array. |
| `tasks` | array | Contains detailed information and metadata for each completed task. |
| `tasks[].result[].id` | string (UUID) | The unique identifier of the completed task required to fetch results. |
| `tasks[].result[].se_type` | string | The target search engine type (e.g., `maps`). |
| `tasks[].result[].endpoint_regular` | string / null | The API path used to collect regular SERP results for the task. |
| `tasks[].result[].endpoint_advanced` | string / null | The API path used to collect advanced SERP results for the task. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
