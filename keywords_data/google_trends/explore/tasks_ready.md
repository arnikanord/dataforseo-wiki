---
type: API Endpoint
title: Keywords data - Google trends - Explore - Tasks ready
description: Documentation for Keywords data - Google trends - Explore - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/explore/tasks_ready
tags: [keywords_data, google_trends, explore, tasks_ready]
timestamp: 2026-07-05T18:24:30.512Z
---
<!-- AUTO:breadcrumbs -->
Up: [google trends overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Trends Explore Completed Tasks

This endpoint retrieves a list of task IDs for completed Google Trends Explore tasks that have not yet been collected. It is designed for standard method users who did not specify a `postback_url` when creating their tasks.

#### Most Important Parameters & Constraints

*   **HTTP Method & Endpoint:** `GET` `https://api.dataforseo.com/v3/keywords_data/google_trends/explore/tasks_ready`
*   **Authentication:** Basic Authentication (using credentials from your DataForSEO API account).
*   **Rate Limits:** Users can make up to **20 API calls per minute**.
*   **Data Delivery Constraints:** 
    *   Each API call returns up to **1,000 tasks** completed within the previous **3 days**.
    *   Tasks that are not collected within **3 days** of completion are automatically permanently removed.
    *   If a `postback_url` was specified, tasks will not appear in this list unless the postback request to your server failed (returning HTTP codes outside the `200–300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
