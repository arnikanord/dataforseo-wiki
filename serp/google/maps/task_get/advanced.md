---
type: Concept
title: Serp - Google - Maps - Task get - Advanced
description: Documentation for Serp - Google - Maps - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/maps/task_get/advanced
tags: [serp, google, maps, task_get, advanced]
timestamp: 2026-07-05T17:17:05.222Z
---
<!-- AUTO:breadcrumbs -->
Up: [maps overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves details and advanced search results for a previously scheduled Google Maps SERP task using its unique system identifier. Users are only charged for posting the task and can fetch the completed results for free within a 30-day retention window.

### Key Parameters

*   **`id`** *(path parameter, string, required)*: The unique 128-bit task identifier in UUID format (e.g., `02261816-2027-0066-0000-c27d02864073`) generated when the task was initially created.

### Constraints and Important Details

*   **Time Limit**: Task results are only stored and accessible via this endpoint for **30 days** after the task is posted.
*   **Sandbox Usage**: Test calls can be executed free of charge by using the dummy UUID `00000000-0000-0000-0000-000000000000` at the sandbox base URL.
*   **Authentication**: Queries require HTTP Basic Authentication using DataForSEO API credentials in the request headers.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
