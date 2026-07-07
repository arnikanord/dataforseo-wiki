---
type: API Endpoint
title: Merchant - Google - Sellers - Tasks ready
description: Documentation for Merchant - Google - Sellers - Tasks ready
resource: https://docs.dataforseo.com/v3/merchant/google/sellers/tasks_ready
tags: [merchant, google, sellers, tasks_ready]
timestamp: 2026-07-05T19:06:40.412Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Shopping Sellers "Tasks Ready" API

This endpoint retrieves a list of completed, uncollected Google Shopping Sellers task IDs when using the Standard method without a `postback_url`. Output results must be fetched separately using the specific task retrieval endpoint.

#### Important Constraints

*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Capacity:** Retrieves up to **1,000 tasks** completed within the **previous 3 days** per call.
*   **Data Retention:** Tasks are automatically removed from this list 3 days after completion or once they have been successfully collected.
*   **Postback Exception:** Tasks configuration with `postback_url` will not appear in this list unless the callback to your server fails (returns code $<200$ or $>300$).

#### Key URL Parameters & Path Variables

*   **`$se`** *(string, Optional Path Variable)*: Specified search engine name (e.g., `google`) to filter completed tasks. 

#### Response Structure Highlight

*   **`tasks`** *(array)*: Contains task metadata and completion details.
    *   **`id`** *(string)*: Unique task identifier in UUID format required to retrieve finalized data.
    *   **`result`** *(array)*: Contains specific endpoint URLs (`endpoint_advanced`, `endpoint_html`) to facilitate immediate data collection.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
