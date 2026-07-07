---
type: API Endpoint
title: Serp - Google - Autocomplete - Tasks ready
description: Documentation for Serp - Google - Autocomplete - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/autocomplete/tasks_ready
tags: [serp, google, autocomplete, tasks_ready]
timestamp: 2026-07-05T17:27:50.713Z
---
<!-- AUTO:breadcrumbs -->
Up: [autocomplete overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** API endpoint retrieves a list of completed, uncollected task IDs for Google Autocomplete and other search engine SERP tasks when using the Standard POST routing method without a postback URL. This list allows systems to identify which task results can now be safely collected via the corresponding GET tasks endpoints.

### Important Constraints
* **Rate Limits:** Up to **20 API calls per minute**.
* **Task Lifespan:** Completed tasks are retained in the list for a maximum of **3 days** (72 hours) until they are collected; collected tasks are automatically removed.
* **Payload Caps:** Each API call returns a maximum of **1,000 completed tasks**.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the callback operation fails (returning a status code outside the HTTP `200`-`300` range).

### Primary Output Parameters

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | The total number of completed task objects returned in the response array. |
| `tasks.id` | string (UUID) | The unique identifier of the completed task ready for collection. |
| `tasks.result.endpoint_regular` | string (URL) | The endpoint path to use for collecting the SERP Regular results. |
| `tasks.result.endpoint_advanced` | string (URL) | The endpoint path to use for collecting the SERP Advanced results. |
| `tasks.result.endpoint_html` | string (URL) | The endpoint path to use for collecting the raw SERP HTML results. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
