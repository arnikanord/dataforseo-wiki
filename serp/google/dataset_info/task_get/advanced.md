---
type: Concept
title: Serp - Google - Dataset info - Task get - Advanced
description: Documentation for Serp - Google - Dataset info - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/dataset_info/task_get/advanced
tags: [serp, google, dataset_info, task_get, advanced]
timestamp: 2026-07-05T17:30:46.112Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset info overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves advanced Search Engine Results Page (SERP) data for Google Dataset Info tasks using a unique task identifier. It returns detailed dataset metadata, such as scholarly citations, dataset providers, authors, licenses, file formats, and covered regions or timeframes.

### Important Parameters & Constraints

*   **`id`** *(string, Required)*: The unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format. Result data remains available for retrieval for up to 30 days after the task is posted.
*   **Sandbox Mode**: Users can test integration with realistic dummy values and no credit charges by using the sandbox UUID: `00000000-0000-0000-0000-000000000000`.
*   **Response Properties**: 
    *   `item_types`: Currently supports search results categorized under the `dataset` item type.
    *   `updated_date` / `start_date` / `end_date`: Returned in UTC format (`yyyy-mm-dd hh-mm-ss +00:00`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
