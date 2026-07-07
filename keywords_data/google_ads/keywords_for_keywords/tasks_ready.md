---
type: API Endpoint
title: Keywords data - Google ads - Keywords for keywords - Tasks ready
description: Documentation for Keywords data - Google ads - Keywords for keywords - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_keywords/tasks_ready
tags: [keywords_data, google_ads, keywords_for_keywords, tasks_ready]
timestamp: 2026-07-05T18:12:40.628Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This endpoint retrieves a list of completed, uncollected task IDs for the "Keywords For Keywords" service, allowing users to identify which tasks are ready to have their results fetched. It serves as an alternative to using postbacks, specifically tracking tasks completed within the last three days that have not yet been queried.

### Key Parameters
The `tasks_ready` endpoint is queried using a **GET** request with no payload. The key fields returned in the JSON response include:

* **`tasks` (array):** An array of wrapper tasks containing metadata about the request.
* **`result` (array):** An array contained within each task that lists individual completed items.
  * **`id` (string):** The unique task identifier in UUID format required to retrieve the final keyword data.
  * **`endpoint` (string):** The specific URL path designated for collecting the results of the completed task.

### Constraints & Limitations
* **Rate Limits:** Users can make a maximum of **20 API calls per minute**.
* **Result Limit:** Each API call can return up to **1,000 tasks** completed within the previous **3 days**.
* **Data Retention:** Tasks are automatically removed from this list once collected, or after **72 hours** (3 days) of inactivity if left uncollected.
* **Postback Exclusion:** If a `postback_url` was specified during task creation, the task will not appear on this list unless the postback notification to your server failed (returning an HTTP status outside the `200-300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
