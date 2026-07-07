---
type: Concept
title: Serp - Baidu - Overview
description: Documentation for Serp - Baidu - Overview
resource: https://docs.dataforseo.com/v3/serp/baidu/overview
tags: [serp, baidu, overview]
timestamp: 2026-07-05T17:48:45.403Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Baidu SERP API delivers highly accurate, localized search engine results from Baidu based on specific keywords, locations, device types, and operating systems. It supports Standard data retrieval via separate POST/GET requests or automated webhooks (postback/pingback), offering Regular, Advanced, and raw HTML data structures.

---

### Important Parameters

*   `keyword` *(string, Required)*: The search term you want to retrieve Baidu SERP results for.
*   `location` *(string/integer, Required)*: The specific location parameter to emulate localized search results.
*   `device` / `os` *(string, Optional)*: Specifies the emulated device (Mobile, Desktop) and operating system (iOS, Android, Windows, macOS).
*   `get_website_url` *(boolean, Optional)*: Set to `true` to return direct target URLs instead of default Baidu encrypted links. **Crucial Note:** Enabling this multiplies the task cost by 10.
*   `depth` *(integer, Optional)*: The number of search results to retrieve (default limit is 10).
*   `postback_url` / `pingback_url` *(string, Optional)*: Endpoint URLs to receive instant notifications or payload delivery upon task completion.

---

### Constraints & Limits

*   **Rate Limits:** Up to 2,000 total POST and GET API calls per minute.
*   **Payload Constraints:** Each POST call can contain a maximum of 100 tasks.
*   **Pricing Multipliers:** Usage of `get_website_url: true` and setting a `depth` value greater than 10 acts as a cost multiplier ($\text{Cost} = \text{Base Price} \times 10 \times (\text{depth}/10)$).

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [organic](organic/index.md)
<!-- /AUTO:child-links -->
