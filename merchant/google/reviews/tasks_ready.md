---
type: API Endpoint
title: Merchant - Google - Reviews - Tasks ready
description: Documentation for Merchant - Google - Reviews - Tasks ready
resource: https://docs.dataforseo.com/v3/merchant/google/reviews/tasks_ready
tags: [merchant, google, reviews, tasks_ready]
timestamp: 2026-07-05T19:08:06.114Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **Get Google Reviews Completed Tasks** endpoint retrieves a list of completed, uncollected task IDs for tasks initiated without a `postback_url`. It allows users who employ the standard queueing method to safely identify ready tasks before fetching their final payloads via the Task GET endpoint.

---

### Important Constraints
* **Rate Limits:** Up to **20 API calls per minute**.
* **Task Lifespan:** Tasks remain in the system for up to **3 days (72 hours)** after completion; uncollected tasks are removed after this period.
* **Payload Size:** Retrieves up to **1,000 tasks** completed within the previous 3 days per API call.
* **Architecture Limitations:** The completed queue updates with a small delay. For volumes exceeding **1,000 tasks per minute**, users should utilize pingbacks/postbacks instead.
* **Postback Exclusion:** Tasks that utilize a `postback_url` will not appear in this list unless the callback delivery fails (receiving an HTTP status code `< 200` or `> 300`).

---

### Critical Parameters
* **Endpoint URLs:** 
  * `GET https://api.dataforseo.com/v3/merchant/google/reviews/tasks_ready` (Google Reviews specific)
  * `GET https://api.dataforseo.com/v3/merchant/$se/tasks_ready` (Specific search engine replacement, e.g., `$se` name)
  * `GET https://api.dataforseo.com/v3/merchant/tasks_ready` (Global Merchant API task ready endpoint)
* **Headers:** 
  * `Authorization`: `Basic` (Base64 encoded `login:password`)
  * `Content-Type`: `application/json`

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
