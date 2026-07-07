---
type: Concept
title: Serp - Youtube - Organic - Overview
description: Documentation for Serp - Youtube - Organic - Overview
resource: https://docs.dataforseo.com/v3/serp/youtube/organic/overview
tags: [serp, youtube, organic, overview]
timestamp: 2026-07-05T17:44:41.116Z
---
<!-- AUTO:breadcrumbs -->
Up: [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The YouTube Organic API delivers top search results from YouTube SERPs based on specific keyword, language, and location parameters. It supports both real-time data retrieval via the Live method and a more cost-effective queue-based retrieval via the Standard method (POST/GET).

### Important Parameters

*   **`keyword`** *(string, required)*: The search term for which you want to retrieve YouTube search results.
*   **`location_code` / `location_name`** *(string/integer, required)*: The location parameter used to emulate accurate local search results.
*   **`language_code` / `language_name`** *(string, required)*: The language parameter to filter the localized search results.
*   **`device`** *(string, optional)*: Specifies the device type for the search emulation; accepts `desktop` or `mobile`.
*   **`os`** *(string, optional)*: Specifies the operating system; options include `windows` or `macos` (for desktop) and `ios` or `android` (for mobile).
*   **`block_depth`** *(integer, optional)*: Specifies the number of results to return (default is 20). Adjusting this above the default limit incrementally increases the task cost.
*   **`postback_url` / `pingback_url`** *(string, optional)*: Callback URLs used to receive notifications or result payloads upon task completion (Standard method only).

### Constraints

*   **Rate Limits**: A maximum of 2,000 combined POST and GET API calls is allowed per minute.
*   **Payload Limits**: Each POST request can contain a maximum of 100 individual tasks.
*   **Billing/Cost Limitations**: Specifying a `block_depth` above the default threshold multiplier (e.g., setting depth to 30 when the default is 20) doubles the billing cost of the task.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
