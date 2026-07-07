---
type: API Endpoint
title: Serp - Youtube - Video comments - Tasks ready
description: Documentation for Serp - Youtube - Video comments - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/youtube/video_comments/tasks_ready
tags: [serp, youtube, video_comments, tasks_ready]
timestamp: 2026-07-05T17:48:05.716Z
---
<!-- AUTO:breadcrumbs -->
Up: [video comments overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed YouTube Video Comments SERP tasks that have not yet been collected. It is designed for standard method integration when `postback_url` is not specified, returning task IDs that can subsequently be retrieved using the 'Task GET' endpoint.

### Important Parameters
* **`$se`** (URL Path Parameter - Optional): Allows filtering the task list by a specific search engine (e.g., `youtube`).
* **`se_type`** (String - Response): Indicates the specific search engine type (e.g., `video_comments`).
* **`id`** (UUID - Response): The unique task identifier used to retrieve the final result data.

### Constraints
* **Rate Limits:** Up to **20 API calls per minute**.
* **Data Retention:** Tasks are kept in the queue for a maximum of **3 days** after completion, or until they are successfully collected.
* **Volume Limits:** Returns up to **1,000 tasks** per API call. If your integration requirements exceed 1,000 tasks per minute, you must use pingbacks/postbacks instead.
* **Postback Exclusion:** Tasks completed with an active `postback_url` will not appear in this list unless your server's postback response code falls outside the successful `200`–`300` HTTP range.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
