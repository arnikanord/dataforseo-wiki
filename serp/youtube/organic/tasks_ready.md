---
type: API Endpoint
title: Serp - Youtube - Organic - Tasks ready
description: Documentation for Serp - Youtube - Organic - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/youtube/organic/tasks_ready
tags: [serp, youtube, organic, tasks_ready]
timestamp: 2026-07-05T17:45:26.914Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Get Youtube Organic SERP Completed Tasks

The `Tasks Ready` endpoint provides a list of completed YouTube organic SERP API task IDs that have not yet been collected. It is designed for standard method integration when a `postback_url` is not specified, allowing you to fetch system IDs before retrieving the actual search results.

#### Important Parameters

* **`$se`** (Path Parameter, Optional): Specifies the search engine name (e.g., `youtube`) to filter completed tasks.
* **`id`** (Response Array, UUID): The unique identifier returned in the `tasks` and `result` arrays used to fetch results in the subsequent 'Task GET' call.
* **`endpoint_regular` / `endpoint_advanced` / `endpoint_html`** (Response, String): The specific URLs allocated for collecting different formats of the completed SERP tasks.

#### Constraints

* **Rate Limit:** Up to 20 API calls per minute.
* **Result Limit:** Each API call returns a maximum of 1,000 completed tasks.
* **Data Retention:** Tasks remain on the list for a maximum of 3 days (72 hours) after completion or until they are collected.
* **Postback Exclusion:** Tasks that successfully trigger a user-defined `postback_url` will not appear on this list.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
