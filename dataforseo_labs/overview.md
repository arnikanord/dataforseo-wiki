---
type: Concept
title: Dataforseo labs - Overview
description: Documentation for Dataforseo labs - Overview
resource: https://docs.dataforseo.com/v3/dataforseo_labs/overview
tags: [dataforseo_labs, overview]
timestamp: 2026-07-05T18:32:01.423Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO Labs API provides instant, comprehensive keyword, SERP, and domain data from proprietary databases covering Google, Amazon, Google Play, and the App Store. Utilizing a real-time "Live" data retrieval method, it eliminates the need for separate queueing and polling requests.

### Important Parameters
* **Credentials:** HTTP Basic Authentication using your API dashboard 'login' and 'password' (or API key).
* **Search Engine Endpoints:** Target-specific paths depending on the database query (Google, Amazon, Google Play, or App Store).

### Constraints
* **Rate Limits:** Maximum of 2,000 API calls per minute.
* **Concurrency Limit:** A maximum of 30 requests can be sent simultaneously.
* **Retrieval Method:** Supports only the "Live" method for real-time delivery; standard asynchronous POST/GET queues are not supported.

<!-- AUTO:child-links -->
## Pages in this section

- [categories list](categories_list.md)
- [filters](filters.md)
- [locations and languages](locations_and_languages.md)
- [status](status.md)
- [amazon](amazon/overview.md)
- [app store](app_store/overview.md)
- [apple](apple/index.md)
- [google](google/overview.md)
- [google play](google_play/overview.md)
<!-- /AUTO:child-links -->
