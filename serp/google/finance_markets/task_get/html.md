---
type: Concept
title: Serp - Google - Finance markets - Task get - Html
description: Documentation for Serp - Google - Finance markets - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/finance_markets/task_get/html
tags: [serp, google, finance_markets, task_get, html]
timestamp: 2026-07-05T17:36:36.343Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance markets overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the raw HTML results of a completed Google Finance Markets task using its unique system identifier. Users are only charged for posting the initial task, and the retrieved HTML content is stored and accessible for free within 7 days of completion.

### Path Parameter
*   `id` *(string, required)*: The unique task identifier in UUID format generated upon task creation.

### Key Response Fields
*   `tasks` *(array)*: Contains the execution details of the requested task.
    *   `result` *(array)*: Holds the search engine metadata along with the scraped data array.
        *   `items` *(array)*: Contains the returned HTML document structure.
            *   `html` *(string)*: The full, raw HTML content of the scanned Google Finance Markets page.
            *   `date` *(string)*: Timestamp of the HTML page scan in UTC format (`yyyy-mm-dd hh-mm-ss +00:00`).

### Constraints
*   **Availability Limit**: Output HTML files can only be requested and retrieved for up to **7 days** after the task has been processed.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
