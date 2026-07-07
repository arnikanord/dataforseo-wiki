---
type: API Endpoint
title: Serp - Baidu - Organic - Tasks ready
description: Documentation for Serp - Baidu - Organic - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/baidu/organic/tasks_ready
tags: [serp, baidu, organic, tasks_ready]
timestamp: 2026-07-05T17:49:50.613Z
---
<!-- AUTO:breadcrumbs -->
Up: [baidu overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### description
The **‘Tasks Ready’** endpoint retrieves a list of completed, uncollected Baidu Organic SERP tasks that did not use a postback URL (or failed delivery). This allows users to obtain task IDs in order to safely fetch results via the Task GET endpoint.

### key_parameters
*   `$se` (string, path parameter): The specific search engine name to filter results (e.g., `baidu`).
*   `Authorization` (string, header): Required authentication using credentials in Basic Base64 encoded format.

### constraints
*   **Rate Limits:** Up to 20 API calls per minute.
*   **Capacity Limit:** Returns a maximum of 1,000 completed tasks per API call.
*   **Time To Live (TTL):** Tasks remain on the list for exactly three days (72 hours) after completion; those not collected within this window are removed.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless your server failed to receive them (responded with http codes `< 200` or `> 300`).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
