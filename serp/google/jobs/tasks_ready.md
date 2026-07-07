---
type: API Endpoint
title: Serp - Google - Jobs - Tasks ready
description: Documentation for Serp - Google - Jobs - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/jobs/tasks_ready
tags: [serp, google, jobs, tasks_ready]
timestamp: 2026-07-05T17:26:36.018Z
---
<!-- AUTO:breadcrumbs -->
Up: [jobs overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **Tasks Ready** API endpoint retrieves a list of completed, uncollected SERP task IDs for the Google Jobs search engine, allowing users of the Standard method to locate tasks that are ready for results retrieval. It is uniquely designed to return task details without charging your account balance, serving as an alternative to postback systems.

---

### Endpoints
*   `GET https://api.dataforseo.com/v3/serp/google/jobs/tasks_ready` (Google Jobs specific)
*   `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready` (Specific search engine replacement)
*   `GET https://api.dataforseo.com/v3/serp/tasks_ready` (Global SERP tasks)

---

### Constraints & Rate Limits
*   **Rate Limit:** Up to **20 API calls per minute**.
*   **Data Limit:** Each call returns up to 1,000 tasks completed within the previous **3 days**.
*   **Retention:** Tasks are automatically removed from the list once collected or after 3 days have elapsed.
*   **Postback Exclusion:** If a task was created with a `postback_url`, it will not appear in this list unless your postback server failed (returned a status code outside the `200-300` HTTP range).

---

### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | array | Contains the list of metadata for ready tasks. |
| `tasks.id` | string | Unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format. |
| `result` | array | Contains detailed payload of completed task references. |
| `result.id` | string | The specific completed task ID used for result collection. |
| `result.endpoint_regular` | string | URL endpoint to collect Standard SERP results (returns `null` if unsupported). |
| `result.endpoint_advanced` | string | URL endpoint to collect Advanced SERP results (returns `null` if unsupported). |
| `result.endpoint_html` | string | URL endpoint to collect HTML SERP results (returns `null` if unsupported). |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
