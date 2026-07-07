---
type: API Endpoint
title: App data - Google - App searches - Tasks ready
description: Documentation for App data - Google - App searches - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/google/app_searches/tasks_ready
tags: [app_data, google, app_searches, tasks_ready]
timestamp: 2026-07-05T19:10:56.607Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint provides a list of completed, uncollected Google App Searches tasks matching the standard method (where `postback_url` was not originally specified). It allows developers to retrieve a list of completed task IDs and their dedicated collection endpoints.

### Key Constraints & Parameters

* **Authentication:** Requires `Basic` authorization using your DataForSEO API credentials.
* **Rate Limits:** Up to **20 API calls per minute**.
* **Result Limits:** Returns up to **1,000 tasks** completed within the previous **3 days** per API call.
* **Storage Limit:** Tasks that are not collected within **3 days** after completion are permanently removed from the ready list.
* **Endpoint Variations:**
  * Specific to Google App Searches: `GET https://api.dataforseo.com/v3/app_data/google/app_searches/tasks_ready`
  * Dynamic Search Engine: `GET https://api.dataforseo.com/v3/app_data/$se/tasks_ready`
  * All App Data APIs: `GET https://api.dataforseo.com/v3/app_data/tasks_ready`

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
