---
type: API Endpoint
title: Serp - Google - Events - Tasks ready
description: Documentation for Serp - Google - Events - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/events/tasks_ready
tags: [serp, google, events, tasks_ready]
timestamp: 2026-07-05T17:21:46.525Z
---
<!-- AUTO:breadcrumbs -->
Up: [events overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint provides a list of completed, uncollected SERP tasks for user accounts employing the Standard retrieval method. It acts as a fallback or polling mechanism to retrieve unique task IDs before pulling full results via the ‘Task GET’ endpoint.

### Important Parameters

* **`$se`** (string, path parameter): The specific search engine name to filter completed tasks (e.g., `google`).
* **`id`** (string/UUID, response body): The unique identifier of a completed task needed to retrieve the task's final results.

### Constraints

* **Rate Limits:** Up to **20 API calls per minute**.
* **Result Limits:** Returns up to **1,000 tasks** completed within the previous **3 days**.
* **TTL (Time to Live):** Tasks are removed from the queue once collected or after **3 days** of inactivity.
* **Notification Rules:** If a `postback_url` was specified in the parent task, the task ID will not appear in this list unless the postback attempt failed (returned a non-2xx status code).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
