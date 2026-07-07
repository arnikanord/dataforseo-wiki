---
type: API Endpoint
title: App data - Apple - App list - Tasks ready
description: Documentation for App data - Apple - App list - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/apple/app_list/tasks_ready
tags: [app_data, apple, app_list, tasks_ready]
timestamp: 2026-07-05T19:16:24.210Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **'Tasks Ready'** endpoint retrieves a list of completed, uncollected Apple App List tasks that were submitted without a `postback_url` (or where the postback failed). It returns unique task IDs which can then be used with the respective 'Task GET' endpoints to collect the final data.

### Request Endpoints
* **Specific to Apple App List:** `GET https://api.dataforseo.com/v3/app_data/apple/app_list/tasks_ready`
* **By Search Engine (`$se`):** `GET https://api.dataforseo.com/v3/app_data/$se/tasks_ready`
* **General App Data:** `GET https://api.dataforseo.com/v3/app_data/tasks_ready`

### Important Constraints & Parameters
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Pagination & Volume:** Each API call returns up to **1000 tasks** completed within the previous **three days**.
* **TTL (Time-To-Live):** Tasks are removed from the list once collected or after **three days** from completion.
* **Postback Exclusion:** Under normal operation, tasks with a specified `postback_url` will not appear in this list unless your server failed to receive the pingback (returned an HTTP status code outside of the `200–300` range).
* **Cost:** This endpoint is entirely free of charge (`cost: 0`).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
