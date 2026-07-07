---
type: API Endpoint
title: Business data - Google - Extended reviews - Tasks ready
description: Documentation for Business data - Google - Extended reviews - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/google/extended_reviews/tasks_ready
tags: [business_data, google, extended_reviews, tasks_ready]
timestamp: 2026-07-05T19:26:50.113Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint provides a list of completed, uncollected tasks for Google Extended Reviews. It serves as an alternative to postbacks, allowing users to retrieve ready task IDs and then collect results manually via a separate fetch.

### Key Details & Constraints
* **Rate Limits:** Up to **20 API calls per minute**.
* **Task Lifespan:** Tasks remain available on this list for up to **3 days** after completion unless they are collected.
* **Pagination & Output Limit:** Each API call returns up to 1,000 tasks.
* **Callback Restrictions:** If a `postback_url` was defined in the initial task creation, the task will not appear on this list unless the callback attempt to your server failed (returning HTTP status `< 200` or `> 300`).
* **Volume Recommendation:** If your workflow requires collecting over 1,000 tasks per minute, use pingbacks/postbacks instead due to processing queue delays.

### Important Fields
* `version` *(string)*: Current API version.
* `tasks_count` *(integer)*: Total number of jobs returned in the current payload.
* `result.id` *(string)*: Unique task identifier in UUID format, required to retrieve the specific task details.
* `result.endpoint` *(string)*: The specific URL required to collect the completed task's final dataset.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
