---
type: API Endpoint
title: App data - Apple - App searches - Tasks ready
description: Documentation for App data - Apple - App searches - Tasks ready
resource: https://docs.dataforseo.com/v3/app_data/apple/app_searches/tasks_ready
tags: [app_data, apple, app_searches, tasks_ready]
timestamp: 2026-07-05T19:15:46.416Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Apple App Searches Completed Tasks API

This endpoint retrieves a list of completed Apple App Searches tasks that have not yet been collected. It is designed for standard (non-postback) integrations to check task statuses and obtain unique task IDs for subsequent data retrieval.

#### Important Parameters

* **Authentication (Headers):** Requires a `Basic` authorization token formatted as `base64(login:password)`.
* **Endpoint Path Parameters:** 
  * `https://api.dataforseo.com/v3/app_data/apple/app_searches/tasks_ready` (Specific to Apple App Searches).
  * `https://api.dataforseo.com/v3/app_data/$se/tasks_ready` (Dynamic search engine parameter replacement, e.g., `$se`).
  * `https://api.dataforseo.com/v3/app_data/tasks_ready` (Global App Data tasks endpoint).

#### System Constraints

* **Rate Limits:** Up to **20 API calls per minute** are allowed.
* **Result Limit:** Each API call returns up to **1,000 tasks** completed within the previous **3 days**.
* **Task Lifespan:** Tasks expire and are permanently removed from the ready queue after **three days (72 hours)** if they are not collected.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the target server fails to receive the postback (returning an HTTP status code outside of the `200–300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
