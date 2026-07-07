---
type: API Endpoint
title: Serp - Google - Finance markets - Tasks ready
description: Documentation for Serp - Google - Finance markets - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/finance_markets/tasks_ready
tags: [serp, google, finance_markets, tasks_ready]
timestamp: 2026-07-05T17:36:05.932Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance markets overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **Tasks Ready** API endpoint retrieves a list of completed, uncollected SERP task IDs generated without a `postback_url` (or tasks where the postback failed). It enables high-volume users to safely buffer and fetch outstanding results before they expire.

### Constraints & Rate Limits
*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Data Volume:** Up to **1,000 completed tasks** can be retrieved per API call.
*   **Data Retention:** Tasks are stored and remains returnable for only **3 days (72 hours)** after completion, provided they have not already been collected.
*   **Postback Exclusions:** If a `postback_url` was specified, the task will not appear in this list unless your server's HTTP response code was `< 200` or `> 300`.

### Key Parameters

#### Path Parameters
*   `$se` *(string, optional)*: The target search engine name (e.g., `google`, `yahoo`).
*   `se_type` *(string, optional)*: Specific search engine subsection (e.g., `finance_markets`).

#### Response Object Fields (JSON)
*   `tasks` *(array)*: Contains list of generated tasks metadata.
    *   `tasks.result` *(array)*: Contains the relevant completed task items.
        *   `tasks.result.id` *(string / UUID)*: The unique task identifier required to collect the final dataset.
        *   `tasks.result.endpoint_regular` *(string)*: API endpoint to retrieve standard results.
        *   `tasks.result.endpoint_advanced` *(string)*: API endpoint to retrieve advanced parsed results.
        *   `tasks.result.endpoint_html` *(string)*: API endpoint to retrieve raw HTML results.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
