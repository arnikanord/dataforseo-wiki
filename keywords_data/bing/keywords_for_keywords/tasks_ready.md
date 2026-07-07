---
type: API Endpoint
title: Keywords data - Bing - Keywords for keywords - Tasks ready
description: Documentation for Keywords data - Bing - Keywords for keywords - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keywords_for_keywords/tasks_ready
tags: [keywords_data, bing, keywords_for_keywords, tasks_ready]
timestamp: 2026-07-05T18:19:10.531Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected tasks for the Bing "Keywords For Keywords" service, returning up to 1,000 tasks per API call. It is designed for standard method tracking where a `postback_url` was not originally specified, allowing users to safely gather task IDs for subsequent data collection.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/bing/keywords_for_keywords/tasks_ready`

### Important Parameters
The endpoint is a parameterless `GET` request, but the returned JSON response contains these key fields in the `tasks.result` array:
*   **`id`** *(string)*: The unique task identifier in UUID format required to fetch the final results.
*   **`endpoint`** *(string)*: The specific URL path designated for collecting the results of the corresponding task.
*   **`tag`** *(string)*: The user-defined identifier originally passed when setting up the task.

### Constraints
*   **Rate Limit:** Up to 20 API calls per minute.
*   **Volumetric Limits:** Retrieves a maximum of 1,000 tasks per call that were completed within the previous 3 days. 
*   **Retention Period:** Tasks are automatically deleted from this list 3 days after completion or immediately after they are collected.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback attempt to your server failed (returning HTTP codes outside the `200`–`300` range).
*   **Volume Recommendation:** If your application processes more than 1,000 tasks per minute, you should use pingbacks/postbacks instead of polling this endpoint due to architectural queue delays.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
