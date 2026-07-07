---
type: Concept
title: Serp - Google - Images - Task get - Html
description: Documentation for Serp - Google - Images - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/images/task_get/html
tags: [serp, google, images, task_get, html]
timestamp: 2026-07-05T17:23:47.243Z
---
<!-- AUTO:breadcrumbs -->
Up: [images overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API retrieves the raw HTML results for a previously submitted Google Images search task using its unique system identifier. Users are only charged for posting the initial task, while the resulting HTML data can be retrieved for free within a 7-day window.

### Connection Metadata

- **Endpoint:** `GET https://api.dataforseo.com/v3/serp/google/images/task_get/html/$id`
- **Authentication:** Basic Auth (using DataForSEO API credentials)
- **Headers:** `Content-Type: application/json`

### Important Parameters & Constraints

- **`id`** (Path Parameter, String, Required): The unique task identifier in UUID format. 
- **Time Constraint:** The identifier remains valid for retrieving the task results for up to **7 days** after the task has been posted.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
