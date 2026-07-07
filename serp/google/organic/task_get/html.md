---
type: Concept
title: Serp - Google - Organic - Task get - Html
description: Documentation for Serp - Google - Organic - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/organic/task_get/html
tags: [serp, google, organic, task_get, html]
timestamp: 2026-07-05T17:13:26.505Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the raw HTML page of Google organic search results for a previously submitted task. Users can fetch these stored results for free using the unique task identifier within 7 days of posting the task.

### Endpoint
`GET https://api.dataforseo.com/v3/serp/google/organic/task_get/html/$id`

### Key Parameters & Constraints

*   **`id`** (Path Parameter, String, Required): 
    *   **Format:** Must be a valid UUID.
    *   **Constraint:** The task identifier is only valid for **7 days** after the task has been created.
*   **`html`** (Response Body, String): 
    *   Contains the retrieved raw HTML data of the Google SERP.
*   **Authentication**: 
    *   Requires HTTP Basic Authentication using your DataForSEO API credentials.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · advanced](advanced.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
