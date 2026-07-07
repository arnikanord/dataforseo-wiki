---
type: API Endpoint
title: Serp - Google - Search by image - Tasks ready
description: Documentation for Serp - Google - Search by image - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/search_by_image/tasks_ready
tags: [serp, google, search_by_image, tasks_ready]
timestamp: 2026-07-05T17:25:06.261Z
---
<!-- AUTO:breadcrumbs -->
Up: [search by image overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected task IDs for search-by-image operations when using the Standard method without a `postback_url`. The returned task IDs can then be used to retrieve specific search results using the 'Task GET' endpoint.

### Important Parameters & Response Fields
* **`tasks` (array)**: Contains metadata and standard system fields for each submitted query block.
* **`result` (array)**: Returned within the `tasks` array, this contains details of the ready-to-collect search tasks.
  * **`id` (string/UUID)**: The unique identifier required to collect the completed task's SERP results.
  * **`endpoint_regular` (string)**: The URL endpoint for collecting results for a regular image search task (returns `null` if unsupported).
  * **`endpoint_advanced` (string)**: The URL endpoint for collecting results of an advanced image search task (returns `null` if unsupported).

### Constraints
* **Rate Limits**: Up to 20 API calls per minute; each call can retrieve a maximum of 1,000 tasks.
* **Lifespan**: Task IDs only remain available for retrieval for up to 3 days after completion and are removed once collected.
* **Postback Exclusion**: Tasks configured with a `postback_url` will not appear on this list unless your destination server failed to receive them (responded with an HTTP status outside the `200`-`300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
