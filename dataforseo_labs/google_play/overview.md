---
type: Concept
title: Dataforseo labs - Google play - Overview
description: Documentation for Dataforseo labs - Google play - Overview
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google_play/overview
tags: [dataforseo_labs, google_play, overview]
timestamp: 2026-07-05T18:41:01.208Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Play endpoints in the DataForSEO Labs API provide comprehensive keyword, app metrics, and SERP data directly from Google Play. Operating exclusively via a Live retrieval method, the API allows developers to quickly analyze app competitors, ranking keywords, bulk app metrics, and keyword intersections for specified mobile applications.

### Important Parameters
*   **Target App Identifier (app_id/URL):** The unique identifier of the target Google Play application used to fetch rankings and competitor data.
*   **POST Array Applications:** A list of up to 20 mobile applications (for the App Intersection endpoint) or up to 1,000 applications (for the Bulk App Metrics endpoint) to compare and analyze simultaneously.

### Constraints
*   **API Limit:** A maximum rate limit of 2,000 API calls per minute.
*   **Endpoint Limits:** 
    *   Bulk App Metrics is restricted to a maximum of 1,000 applications per request.
    *   App Intersection is restricted to a maximum of 20 applications per request.
*   **Retrieval Method:** Supports only the "Live" method, which provides instant results but does not support asynchronous POST/GET queuing.

<!-- AUTO:child-links -->
## Pages in this section

_No child pages recorded._
<!-- /AUTO:child-links -->
