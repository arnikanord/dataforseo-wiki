---
type: Concept
title: Serp - Naver - Overview
description: Documentation for Serp - Naver - Overview
resource: https://docs.dataforseo.com/v3/serp/naver/overview
tags: [serp, naver, overview]
timestamp: 2026-07-05T17:55:31.121Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Naver SERP API retrieves the top 15 organic, paid, and extra SERP elements (such as images, local packs, and videos) or raw HTML from the Naver search engine based on a specified keyword, device, and OS. Operating via the Standard method (asynchronous POST/GET), it ignores personalized search factors and does not require language or location parameters, though results vary based on the query search language.

### Important Parameters

*   **`keyword`** (string, required): The search query; can be specified in any language to influence search results.
*   **`device`** (string, optional): The device type for the search. Allowed values: `desktop`, `mobile`.
*   **`os`** (string, optional): The operating system. Allowed values: `Windows` or `macOS` (for desktop); `iOS` or `Android` (for mobile).
*   **`postback_url`** / **`pingback_url`** (string, optional): Endpoints to receive notifications or payload results automatically once the task is completed.
*   **`depth`** (integer, optional): The number of search results to retrieve (default is 15); increasing this value scales retrieval billing proportionally.

### Constraints

*   **API Rate Limit:** A maximum of 2,000 combined POST and GET API calls per minute is allowed.
*   **Payload Limit:** Each POST request can contain a maximum of 100 individual tasks.
*   **Billing/Depth Constraint:** Tasks are billed in increments of the default depth (every 15 results count as a single billable unit).
*   **Method Support:** Only the **Standard method** (separate POST to initiate and GET to retrieve) is supported; live real-time (Live) retrieval is not offered.

<!-- AUTO:child-links -->
## Pages in this section

- [organic](organic/index.md)
<!-- /AUTO:child-links -->
