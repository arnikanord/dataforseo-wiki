---
type: API Endpoint
title: Business data - Trustpilot - Reviews - Tasks ready
description: Documentation for Business data - Trustpilot - Reviews - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/trustpilot/reviews/tasks_ready
tags: [business_data, trustpilot, reviews, tasks_ready]
timestamp: 2026-07-05T19:29:10.907Z
---
<!-- AUTO:breadcrumbs -->
Up: [trustpilot overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Trustpilot Reviews Completed Tasks API

The `Tasks Ready` endpoint retrieves a list of completed, uncollected Trustpilot reviews task IDs that were submitted without a `postback_url` (or where the postback delivery failed). These task IDs can subsequently be used to fetch the actual reviews data using the 'Task GET' endpoint.

---

### Important Parameters & Response Fields

#### Request Path Variables
* `$se` *(string)*: Optional path variable representing the search engine name (e.g., `trustpilot`).

#### Key Response Fields
* `tasks` *(array)*: Array containing metadata for the processed request.
  * `id` *(string, UUID)*: Unique task identifier in the DataForSEO system.
  * `result` *(array)*: Contains the payload of ready task items.
    * `id` *(string, UUID)*: The target identifier of the completed task ready for collection.
    * `endpoint` *(string)*: The specific URL endpoint to use for collecting the task's results.

---

### Constraints

* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Result Retention:** Task IDs are only stored for **3 days (72 hours)** after completion; uncollected tasks are deleted after this window.
* **Pagination Limits:** Each API call returns up to **1000 tasks** completed within the previous three days.
* **Architecture Latency:** High-volume users requiring >1000 tasks/minute should use pingbacks/postbacks instead of polling this endpoint due to architectural queue delays.
* **Postback Exclusion:** Tasks that specify a `postback_url` will not appear in this list unless the callback request to the user's server fails (returns a status code outside the `200-300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
