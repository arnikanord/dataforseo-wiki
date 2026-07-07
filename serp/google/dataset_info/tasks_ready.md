---
type: API Endpoint
title: Serp - Google - Dataset info - Tasks ready
description: Documentation for Serp - Google - Dataset info - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/dataset_info/tasks_ready
tags: [serp, google, dataset_info, tasks_ready]
timestamp: 2026-07-05T17:30:30.617Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset info overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The "Tasks Ready" endpoint returns a list of completed, uncollected SERP API tasks that were submitted using the Standard method without a `postback_url`. This allows users to obtain unique task IDs (UUIDs) required to subsequently fetch the actual SERP results via the "Task GET" endpoint.

---

### Endpoints
*   **Google Dataset Info Specific:** `GET https://api.dataforseo.com/v3/serp/google/dataset_info/tasks_ready`
*   **Search Engine Specific:** `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready`
*   **Global SERP Tasks:** `GET https://api.dataforseo.com/v3/serp/tasks_ready`

---

### Constraints & Rate Limits
*   **Rate Limit:** Up to **20 API calls per minute**.
*   **Payload Limit:** Returns a maximum of **1,000 tasks** per API call.
*   **Data Retention:** Tasks are kept in the list for up to **3 days (72 hours)** after completion; once collected or expired, they are removed.
*   **Postback Exception:** Tasks successfully delivered via `postback_url` will not appear in this list unless your server's response code falls outside the `200–300` HTTP range.

---

### Important Output Parameters (JSON Response)
*   **`tasks_count`** *(integer)*: The total number of tasks returned in the response array.
*   **`tasks.id`** *(string)*: Unique task identifier in UUID format used to query and fetch the final results.
*   **`tasks.result.se_type`** *(string)*: The specific search engine type (e.g., `dataset_info`).
*   **`tasks.result.endpoint_regular / endpoint_advanced / endpoint_html`** *(string)*: The specific URL endpoints available for collecting the completed SERP data.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
