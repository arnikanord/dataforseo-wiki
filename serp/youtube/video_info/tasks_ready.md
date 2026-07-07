---
type: API Endpoint
title: Serp - Youtube - Video info - Tasks ready
description: Documentation for Serp - Youtube - Video info - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/youtube/video_info/tasks_ready
tags: [serp, youtube, video_info, tasks_ready]
timestamp: 2026-07-05T17:44:16.013Z
---
<!-- AUTO:breadcrumbs -->
Up: [video info overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### YouTube Video Info SERP Tasks Ready Endpoint

The `Tasks Ready` endpoint retrieves a list of completed YouTube Video Info SERP tasks whose results have not yet been retrieved, returning up to 1,000 task IDs completed within the last three days. It is designed for standard search queues where no `postback_url` was specified, or where postback attempts failed.

---

### Important Parameters

* **`$se`** *(string, path parameter, optional)*: Allows filtering the ready tasks list by a specific search engine (e.g., `youtube`).
* **`id`** *(string, response)*: The unique task identifier returned in the `UUID` format, used to fetch the actual search results via the 'Task GET' endpoint.
* **`tag`** *(string, response)*: A user-defined task identifier returned in the result array to match local system records.

---

### Constraints

* **Rate Limit**: Maximum of **20 API calls per minute**.
* **Data Retention**: Tasks are only retained in this list for up to **3 days** after completion, or until they are fetched via the GET endpoint.
* **Postback Exclusion**: Tasks that successfully trigger a user-defined `postback_url` (response codes `200` to `300`) will not appear on this list.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
