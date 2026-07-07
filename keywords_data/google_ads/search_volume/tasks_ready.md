---
type: API Endpoint
title: Keywords data - Google ads - Search volume - Tasks ready
description: Documentation for Keywords data - Google ads - Search volume - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/tasks_ready
tags: [keywords_data, google_ads, search_volume, tasks_ready]
timestamp: 2026-07-05T18:10:25.609Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected Google Ads "Search Volume" tasks that were created without a `postback_url`. It provides the unique task IDs necessary to subsequently download the full results using the 'Task GET' endpoint.

### Important Constraints
* **Rate Limits:** Up to 20 API calls per minute.
* **Volume Limits:** Each API call returns up to 1,000 tasks.
* **Data Retention:** Tasks remain on the list for a maximum of 3 days after completion; once collected, they are removed.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback notification failed (returned an HTTP status code outside of `200` to `300`).

### Key Response Parameters
* **`tasks.id`** *(string)*: Unique task identifier in UUID format.
* **`tasks.result.id`** *(string)*: Unique identifier of the completed task ready for collection.
* **`tasks.result.endpoint`** *(string)*: The specific URL endpoint where you can collect the results for the completed task.
* **`tasks_count`** *(integer)*: The total number of tasks returned in the `tasks` array.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
