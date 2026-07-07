---
type: API Endpoint
title: App data - Google - App info - Tasks ready
description: Documentation for App data - Google - App info - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/google/app_info/tasks_ready
tags: [app_data, google, app_info, tasks_ready]
timestamp: 2026-07-05T19:12:56.210Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** API endpoint retrieves a list of completed, uncollected Google App Info tasks when using the Standard method without a `postback_url`. It allows users to obtain task IDs to fetch results later with the respective task collection endpoints.

### Key Parameter

*   `$se` *(string, optional URL segment)*: Specifies the name of the search engine (e.g., `google`) to filter completed tasks.

### Constraints & Limitations

*   **Rate Limits:** Users can make up to **20 API calls per minute**.
*   **Response Limits:** Each API call returns a maximum of **1,000 tasks** completed within the previous **3 days**.
*   **Retention Period:** Completed tasks are purged from the queue after **3 days** if they are not collected, or immediately upon collection.
*   **Callback Restriction:** Tasks sent with a `postback_url` will not appear in this list unless the callback request to the user's server failed (returning HTTP codes `< 200` or `> 300`).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
