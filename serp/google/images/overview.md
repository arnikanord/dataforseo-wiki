---
type: Concept
title: Serp - Google - Images - Overview
description: Documentation for Serp - Google - Images - Overview
resource: https://docs.dataforseo.com/v3/serp/google/images/overview
tags: [serp, google, images, overview]
timestamp: 2026-07-05T17:22:31.317Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The Google Images SERP API delivers the top 100 search results from the Google Images vertical tab, customized by keyword, search engine, and location parameters while omitting personalized user search factors. Users can fetch data in real-time using the Live method, or asynchronously via the cost-effective Standard method which supports pingback/postback notifications and raw HTML or structured JSON outputs.

### Important Parameters

*   **`keyword`** *(string, Required)*: The search term or phrase to retrieve Google Image results for.
*   **`location`** / **`search engine`** *(string, Required)*: Parameters to specify the geographic location and search engine domain to ensure localized results layout emulation.
*   **`depth`** *(integer, Optional)*: The number of results to fetch (default is 100). Specifying values above the default (e.g., 150) increases the task billing multiplier (e.g., billed as 2 tasks).
*   **`pingback_url`** / **`postback_url`** *(string, Optional)*: Callback URLs used in the Standard method to notify your system or deliver results automatically upon task completion.
*   **`function`** *(string, Optional)*: Identifies the data payload type (`advanced` for structured JSON or `html` for raw pages) when setting a `postback_url`.

### Constraints

*   **Device Limit**: Google Images results are strictly constrained to `desktop` emulation only.
*   **Operating Systems**: Supported OS configurations are limited to `Windows` and `macOS`.
*   **Rate Limits**: The API restricts traffic to a maximum of 2,000 combined POST and GET calls per minute.
*   **Batch Constraints**: Each POST request payload is restricted to a maximum of 100 individual tasks.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
