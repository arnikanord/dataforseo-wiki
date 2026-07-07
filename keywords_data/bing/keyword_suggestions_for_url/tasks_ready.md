---
type: API Endpoint
title: Keywords data - Bing - Keyword suggestions for url - Tasks ready
description: Documentation for Keywords data - Bing - Keyword suggestions for url - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/tasks_ready
tags: [keywords_data, bing, keyword_suggestions_for_url, tasks_ready]
timestamp: 2026-07-05T18:21:15.619Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed task IDs for Bing Ads "Keyword Suggestions For URL" that have not been collected yet when using the Standard queueing method. It is designed for low-to-medium volume users to identify ready tasks before retrieving the final results through a secondary GET request.

### Important Constraints
* **Rate Limits:** Up to 20 API calls per minute.
* **Volume Limits:** Each API call returns up to 1,000 tasks completed within the previous 3 days. 
* **Data Retention:** Tasks are automatically removed from the list after 3 days if not collected, or immediately upon collection.
* **Postback Exclusions:** If a `postback_url` was specified, tasks will not appear in this list unless the callback attempt to your server fails (returning an HTTP status code outside of the `200-300` range).

### Key Parameters

#### Request
This is a **GET** (or empty payload **POST**) request that relies on basic HTTP authentication. No path or body parameters are required for the standard query.

*   `Authorization` *(Header)*: `Basic <credentials>` (Base64-encoded `username:password`).

#### Response (Key Fields inside `tasks[].result[]`)
*   `id` *(string)*: Unique task identifier in UUID format, used to fetch the payload from the Task GET endpoint.
*   `endpoint` *(string)*: The specific API URL used to collect the final task results.
*   `date_posted` *(string)*: The date and time when the task was originally submitted (UTC format).
*   `tag` *(string)*: A user-defined custom identifier assigned to the task when it was created.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
