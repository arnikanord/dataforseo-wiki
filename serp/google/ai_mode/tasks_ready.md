---
type: API Endpoint
title: Serp - Google - Ai mode - Tasks ready
description: Documentation for Serp - Google - Ai mode - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/ai_mode/tasks_ready
tags: [serp, google, ai_mode, tasks_ready]
timestamp: 2026-07-05T17:15:25.530Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai mode overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** endpoint retrieves a list of completed, uncollected tasks and their associated UUIDs for the Google AI Mode SERP API (or other specified search engines). It is designed for standard integration methods that do not use postbacks/pingbacks to identify which task IDs are ready for retrieval via the GET endpoint.

---

### Important Parameters

* **`$se`** *(URL Path Parameter, Optional)*: The name of the specific search engine (e.g., `google`). Replaces the placeholder in the generic endpoint path: `/v3/serp/$se/tasks_ready`.
* **`id`** *(Response Body, string)*: The unique task identifier in UUID format returned within the `tasks.result` array, used to fetch the actual SERP data.
* **`tag`** *(Response Body, string)*: A user-defined task identifier returned in the payload to help organize and match completed jobs.

---

### Constraints

* **Rate Limits**: Users are restricted to a maximum of **20 API calls per minute**.
* **Data Retention**: Tasks remain on the list for a maximum of **3 days (72 hours)** after completion; once collected, or after this period, they are removed.
* **Volume Limits**: Each API call can return a maximum of **1,000 tasks** completed within the previous three days.
* **Callback Restrictions**: If a `postback_url` was specified during task creation, the task will not appear on this list unless the callback request to your server failed (responded with an HTTP status code `< 200` or `> 300`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
