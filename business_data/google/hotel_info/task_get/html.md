---
type: Concept
title: Business data - Google - Hotel info - Task get - Html
description: Documentation for Business data - Google - Hotel info - Task get - Html
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_info/task_get/html
tags: [business_data, google, hotel_info, task_get, html]
timestamp: 2026-07-05T19:24:46.511Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [business data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves unstructured HTML data for a specific hotel entity from the Google Hotels platform based on a previously set task. The returned HTML matches the search results generated for the designated hotel, location, and language parameters at the time the task was created.

### HTTP Request
`GET https://api.dataforseo.com/v3/business_data/google/hotel_info/task_get/html/$id`

### Important Parameters & Constraints

*   **`id`** (string, Required): The unique task identifier in UUID format. Content fetched with this ID is stored and accessible for up to **7 days** after task creation.
*   **Authentication**: Requires Basic Authentication matching your DataForSEO API credentials.
*   **Response payload limits**: The retrieved HTML pages are delivered inside the `tasks.result.items` array where each page contains metadata like the timestamp of the scan (`date`) and the raw structural markup (`html`).

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
