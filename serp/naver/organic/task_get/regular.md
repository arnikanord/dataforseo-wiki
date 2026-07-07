---
type: Concept
title: Serp - Naver - Organic - Task get - Regular
description: Documentation for Serp - Naver - Organic - Task get - Regular
resource: https://docs.dataforseo.com/v3/serp/naver/organic/task_get/regular
tags: [serp, naver, organic, task_get, regular]
timestamp: 2026-07-05T17:56:30.514Z
---
<!-- AUTO:breadcrumbs -->
Up: [naver overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves organic search engine results page (SERP) data from Naver using a specific task identifier. It returns structured JSON data containing organic and paid search results metadata, which remains accessible for free for 30 days after the initial task submission.

### Endpoint
`GET https://api.dataforseo.com/v3/serp/naver/organic/task_get/regular/$id`

### Key Parameters & Constraints

*   **`id`** *(path parameter, string, required)*: The unique task identifier in UUID format returned when creating the task.
*   **Authentication**: Requires HTTP Basic Authentication using DataForSEO API credentials in the header.
*   **Response Availability**: Task results can be fetched at any time for up to 30 days after the task is posted.
*   **Result Limits**: This standard endpoint only parses and returns details for `organic` and `paid` element types within the SERP items array.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
