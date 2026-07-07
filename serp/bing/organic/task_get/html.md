---
type: Concept
title: Serp - Bing - Organic - Task get - Html
description: Documentation for Serp - Bing - Organic - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/bing/organic/task_get/html
tags: [serp, bing, organic, task_get, html]
timestamp: 2026-07-05T17:42:07.024Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bing Organic HTML Results API

This API endpoint retrieves the raw HTML content of a Bing search engine results page (SERP) associated with a previously submitted task. Results are stored and accessible for up to 7 days after the task is completed.

#### Endpoint
`GET https://api.dataforseo.com/v3/serp/bing/organic/task_get/html/$id`

#### Important Parameters & Constraints

*   **`id`** *(Path Parameter, string, Required)*: The unique task identifier in UUID format generated when the task was initially posted.
*   **Availability**: Task results can be fetched free of charge within **7 days** of task creation; after 7 days, the data is removed.
*   **Authentication**: Requires Basic Authentication utilizing your DataForSEO account credentials (passed in the Authorization header).

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · advanced](advanced.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
