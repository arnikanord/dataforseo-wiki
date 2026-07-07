---
type: Concept
title: Serp - Bing - Overview
description: Documentation for Serp - Bing - Overview
resource: https://docs.dataforseo.com/v3/serp/bing/overview
tags: [serp, bing, overview]
timestamp: 2026-07-05T17:40:11.246Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Bing SERP API delivers highly accurate, location-specific search results by emulating precise search engine settings while ignoring user personalization and search history. It supports Regular, Advanced, and HTML data extraction across mobile and desktop devices using either real-time (Live) or cost-effective asynchronous (Standard) delivery methods.

### Important Parameters

*   **`keyword`** *(string, Required)*: The specific search term you want to retrieve SERP results for.
*   **`location` / `language`** *(string, Required)*: Geographical and language identifiers used to return localized search results.
*   **`device` / `os`** *(string, Optional)*: Specifies the emulation device (Mobile, Desktop) and operating system (iOS, Android, Windows, macOS).
*   **`depth`** *(integer, Optional)*: Defines the number of search results to retrieve; setting this above the default limits (typically 10) increases the task cost dynamically.
*   **`postback_url` / `pingback_url`** *(string, Optional)*: Return endpoints used in the Standard method to notify or deliver results instantly upon task completion.

### Constraints

*   **Rate Limits**: Maximum of 2,000 total POST and GET API calls per minute.
*   **Payload Limits**: Each POST request can contain a maximum of 100 individual tasks.
*   **Function Constraints**: If utilizing the `postback_url` parameter, you must explicitly define the delivery function as either `regular` or `html`.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [organic](organic/index.md)
<!-- /AUTO:child-links -->
