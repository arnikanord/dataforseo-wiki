---
type: API Endpoint
title: Business data - Trustpilot - Search - Tasks ready
description: Documentation for Business data - Trustpilot - Search - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/trustpilot/search/tasks_ready
tags: [business_data, trustpilot, search, tasks_ready]
timestamp: 2026-07-05T19:28:35.612Z
---
<!-- AUTO:breadcrumbs -->
Up: [trustpilot overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** API endpoint retrieves a list of completed, uncollected Trustpilot Search task IDs created within the budget of the last 3 days. It acts as an alternative to postbacks (webhooks) for collecting task results, allowing you to fetch system IDs before polling for data.

---

### Important Parameters

*   **`Basic Authentication`** (Required): Requires an API login and password encoded in Base64 passed via the `Authorization` header.
*   **`tasks`** (Response Array): Contains the collection of completed tasks ready for retrieval.
    *   **`id`** (UUID string): The unique identifier of the completed task.
    *   **`endpoint`** (String URL): The specific API endpoint path required to collect the task's results.

---

### Constraints

*   **Rate Limits:** Up to **20 API calls per minute** are allowed.
*   **Batch Limits:** Each API call returns a maximum of **1000 tasks** completed within the last **3 days**.
*   **Data Retention:** Tasks will be removed from this list once they are collected, or automatically pruned **3 days** after task completion.
*   **Postback Limitation:** If a `postback_url` was specified during task creation, the task will not appear on this list unless the callback request to your server fails (returning an HTTP status code outside of `200-300`).

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
