---
type: API Endpoint
title: Serp - Google - Finance ticker search - Tasks ready
description: Documentation for Serp - Google - Finance ticker search - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/finance_ticker_search/tasks_ready
tags: [serp, google, finance_ticker_search, tasks_ready]
timestamp: 2026-07-05T17:39:35.828Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance ticker search overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed, uncollected tasks for the Google Finance Ticker Search SERP (or generic SERP search engines) that do not use a `postback_url`. It acts as a polling mechanism containing task IDs, allowing you to fetch the actual task results subsequently using the 'Task GET' endpoint.

### Endpoints
*   **Google Finance Ticker Search:** `GET https://api.dataforseo.com/v3/serp/google/finance_ticker_search/tasks_ready`
*   **Specific Search Engine / Type:** `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready`
*   **General SERP API:** `GET https://api.dataforseo.com/v3/serp/tasks_ready`

### Important Constraints
*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Pagination & Windows:** Returns up to **1,000 tasks** completed within the previous **3 days** per API call.
*   **Retention:** Tasks are removed from this list once they are collected, or automatically expired after **3 days**.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback request to your server fails (returns HTTP code < `200` or > `300`).

### Key Parameters
*   `$se` *(path, string)*: Optional placeholder to filter by a specific search engine (e.g., `google`).
*   `tasks` *(response, array)*: Array containing metadata for each completed task.
    *   `id` *(string)*: Unique task identifier in UUID format.
    *   `result[].id` *(string)*: Unique task identifier within the results array.
    *   `result[].endpoint_regular` *(string)*: API URL endpoint to retrieve the completed SERP Regular results.
    *   `result[].endpoint_advanced` *(string)*: API URL endpoint to retrieve the completed SERP Advanced results.
    *   `result[].endpoint_html` *(string)*: API URL endpoint to retrieve the raw SERP HTML results.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
