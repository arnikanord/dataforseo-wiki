---
type: Concept
title: Serp - Seznam - Overview
description: Documentation for Serp - Seznam - Overview
resource: https://docs.dataforseo.com/v3/serp/seznam/overview
tags: [serp, seznam, overview]
timestamp: 2026-07-05T17:53:31.515Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

The Seznam SERP API retrieves search engine results pages from Seznam, the dominant search engine in the Czech Republic, tailored to specific keywords, locations, and devices. It supports Advanced, Regular, and HTML data extraction methods using a two-step POST/GET Standard request flow.

### Important Parameters

*   **`depth`**: *Integer*. Sets the number of search results to retrieve (default is 10). Depths greater than 10 incur additional charges calculated as `cost = base_price * (depth/10)` rounded up to the nearest ten.
*   **`location`**: *String / Integer*. Restricts search results to a specific geographic location.
*   **`language`**: *String*. Restricts results to a specific language; note that **only the Czech language** is supported.
*   **`device` / `os`**: *String*. Specifies the emulation environment. Supported combinations are Mobile (iOS, Android) and Desktop (Windows, macOS).
*   **`postback_url` / `pingback_url`**: *String (URL)*. Optional webhook endpoints to receive completion notifications or payload results automatically.

### Constraints

*   **Rate Limits**: Maximum of 2,000 total POST and GET API calls per minute.
*   **Payload Limits**: Individual POST requests must contain no more than 100 tasks.
*   **Language Constraint**: The API strictly supports only the Czech language parameter.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [organic](organic/index.md)
<!-- /AUTO:child-links -->
