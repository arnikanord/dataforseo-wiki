---
type: API Endpoint
title: Serp - Yahoo - Organic - Task post
description: Documentation for Serp - Yahoo - Organic - Task post
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/task_post
tags: [serp, yahoo, organic, task_post]
timestamp: 2026-07-05T17:51:51.215Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Yahoo Organic SERP Tasks API allows users to programmatically submit search query tasks to retrieve specific Yahoo organic search engine results pages (SERPs). Results are targeted by location, language, and device settings, and can be retrieved using unique task identifiers or real-time webhooks (pingbacks/postbacks).

### Important Parameters

#### Request Parameters (Inside JSON Task Array)
*   `keyword` (string, **Required**): The search query, supporting up to 700 characters. Specifying a direct `url` can bypass this requirement.
*   `location_code` (integer) / `location_name` (string) / `location_coordinate` (string - format: `latitude,longitude,radius`): **Required** to specify location if `url` is not set. 
*   `language_code` (string) / `language_name` (string): **Required** to specify language if `url` is not set.
*   `priority` (integer, Optional): Task execution priority. Takes values of `1` (normal, default) or `2` (high execution speed, additional charges apply).
*   `device` (string, Optional): Targeting device. Accepts `desktop` (default) or `mobile`.
*   `depth` (integer, Optional): The parsing depth representing the number of results to extract (default is `6`, maximum is `700`, billed per SERP crawled).
*   `postback_url` (string, Optional): The target URL coordinates for receiving GZIP-compressed JSON results upon task completion (requires `postback_data`).

### Constraints
*   **Payload Volume:** Accepts up to 2,000 API calls per minute, with a maximum limit of 100 tasks per individual POST request. Submitting more than 100 tasks in a single call returns error code `40006`.
*   **Encoding & Formatting:** All data must be sent in JSON format (UTF-8 encoded). URL-decoded search characters such as `%` must be sent as `%25` and `+` as `%2B`.
*   **Webhook Timeout:** If the client server does not respond within 10 seconds of a pingback/postback delivery attempt, the connection will timeout and the task will transfer to the "Tasks Ready" retrieval endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [live · regular](live/regular.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
