---
type: Concept
title: Serp - Google - Finance quote - Task get - Html
description: Documentation for Serp - Google - Finance quote - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/finance_quote/task_get/html
tags: [serp, google, finance_quote, task_get, html]
timestamp: 2026-07-05T17:38:20.817Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance quote overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Finance Quote HTML API allows you to retrieve the raw HTML search results of a previously posted Google Finance task. The task results can be retrieved for free within 7 days of posting the task.

### Endpoint
`GET https://api.dataforseo.com/v3/serp/google/finance_quote/task_get/html/$id`

### Crucial Parameters and Constraints

*   **`id`** (string, required): A unique, system-generated task identifier in UUID format passed as a path parameter.
*   **Authentication**: Requires Basic Authentication (use your DataForSEO credentials).
*   **Validity**: Task results are only stored and accessible for up to **7 days** after the task is posted.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
