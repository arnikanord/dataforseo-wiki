---
type: Concept
title: Serp - Google - Images - Live - Advanced
description: Documentation for Serp - Google - Images - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/images/live/advanced
tags: [serp, google, images, live, advanced]
timestamp: 2026-07-05T17:24:08.116Z
---
<!-- AUTO:breadcrumbs -->
Up: [images overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Google Images SERP API

The Live Google Images SERP API provides real-time data on the top 100 Google Image search results for a specified keyword, search engine locale, and geographic location. It delivers granular SERP information, including advanced elements like refinement chips, carousels, and related searches, directly via a single POST request.

---

### Important Parameters

#### Request Body (JSON Array)
*   `keyword` *(string, **Required**)*: The search term (up to 700 characters). Special search operators (e.g., `site:`, `filetype:`) multiply the task cost by 5. The `cache:` parameter is not supported.
*   `location_code` *(integer, **Required** if `location_name` or `location_coordinate` is not specified)*: Unique search engine location code (e.g., `2840`).
*   `language_code` *(string, **Required** if `language_name` is not specified)*: Unique search engine language code (e.g., `en`).
*   `depth` *(integer, Optional)*: The number of results to parse from the SERP. Default is `100`; maximum is `200`.
*   `os` *(string, Optional)*: Operating system for desktop search emulation. Options are `windows` (default) or `macos`.

---

### Constraints & Limitations
*   **Request Limits:** Supports up to 2,000 API calls per minute, with each Live SERP API call limited to exactly one task object in the payload.
*   **Device Limitation:** This specific API only supports and provides results for desktop search engine results.
*   **Billing/Cost:** Accounts are charged per task request (based on search volume/depth), with auto-refunds applied to account balances if the engine yields fewer results than the specified `depth`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
