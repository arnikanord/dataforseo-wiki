---
type: API Endpoint
title: Serp - Google - Finance quote - Tasks ready
description: Documentation for Serp - Google - Finance quote - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/finance_quote/tasks_ready
tags: [serp, google, finance_quote, tasks_ready]
timestamp: 2026-07-05T17:37:40.638Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance quote overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** endpoint retrieves a list of completed, uncollected SERP API tasks that were submitted without a `postback_url`. It allows users who bypass the webhook method to fetch task IDs so they can subsequently retrieve results using the Task GET endpoint.

### Important Parameters

* **`$se`** (string, path parameter): Optional placeholder in the URL path (`/v3/serp/$se/tasks_ready`) to filter completed tasks by a specific search engine (e.g., `google`).
* **`id`** (string, JSON response): The unique task identifier returned in UUID format, used to request the actual HTML/JSON results.
* **`endpoint_regular` / `endpoint_advanced` / `endpoint_html`** (string, JSON response): Specific endpoint URLs provided in the response to directly collect the completed task's results based on the task type.

### Constraints

* **Rate Limit**: Users can make a maximum of **20 API calls per minute**.
* **Result Limit**: Up to **1,000 tasks** can be returned per single API call.
* **Data Retention**: Tasks remain available on the list for a maximum of **3 days (72 hours)** after completion; uncollected tasks are deleted after this window.
* **Postback Exclusion**: Tasks configured with a `postback_url` will not appear on this list unless the postback delivery failed (i.e., your server returned an HTTP response code outside the 200–300 range).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
