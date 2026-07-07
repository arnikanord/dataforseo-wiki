---
type: Concept
title: Serp - Google - Local finder - Task get - Html
description: Documentation for Serp - Google - Local finder - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/local_finder/task_get/html
tags: [serp, google, local_finder, task_get, html]
timestamp: 2026-07-05T17:18:36.718Z
---
<!-- AUTO:breadcrumbs -->
Up: [local finder overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This API endpoint retrieves raw HTML results for completed Google Local Finder search engine tasks using a unique task identifier. It allows users to download the raw HTML source of the scanned SERP pages within 7 days of posting the task at no additional cost.

### Endpoint
`GET https://api.dataforseo.com/v3/serp/google/local_finder/task_get/html/$id`

### Crucial Parameters

#### Path Parameter
* **`$id`** (string, Required): The unique task identifier in UUID format returned when the task was initially created.

#### Key Response Data Fields
* **`tasks`** (array): Contains metadata and execution details for the requested task.
  * **`result`** (array): Wraps the delivery payload.
    * **`items`** (array): Contains the actual structured HTML payload.
      * **`html`** (string): The raw HTML content of the scanned Google Local Finder results page.
      * **`page`** (integer): The sequence/serial number of the returned HTML page.

### Constraints
* **Availability Window**: Task results can only be retrieved for up to **7 days** after the task has been posted.
* **Authentication**: Requires HTTP Basic Authentication using credentials (`login` and `password`) obtained from the DataForSEO dashboard.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
