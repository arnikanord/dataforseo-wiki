---
type: Concept
title: Dataforseo labs - Amazon - Overview
description: Documentation for Dataforseo labs - Amazon - Overview
resource: https://docs.dataforseo.com/v3/dataforseo_labs/amazon/overview
tags: [dataforseo_labs, amazon, overview]
timestamp: 2026-07-05T18:43:41.208Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Amazon in DataForSEO Labs API provides comprehensive, real-time insights into Amazon keyword search volumes, product rankings, and competitor ASIN intersections. Operating exclusively via high-speed Live endpoints, it allows users to instantly retrieve data for market research and product performance optimization without managing separate post-and-get queues.

### Important Parameters
*   **POST Array Keywords (Bulk Search Volume):** Accepts up to 1,000 specified keywords per request to retrieve search volumes.
*   **ASIN / Product Target:** Used across product ranking, competitor, and intersection endpoints to specify the target Amazon listing.
*   **Sandbox Parameter:** Allows testing and evaluation of API functionalities free of charge in the designated Sandbox environment.

### Constraints
*   **Rate Limit:** Supported traffic is capped at a maximum of 2,000 API calls per minute (increases available upon request).
*   **Retrieval Method:** Strictly supports the Live method of data retrieval, delivering instant synchronous responses instead of asynchronous queues.

<!-- AUTO:child-links -->
## Pages in this section

- [bulk search volume](bulk_search_volume/index.md)
- [product competitors](product_competitors/index.md)
- [product keyword intersections](product_keyword_intersections/index.md)
- [product rank overview](product_rank_overview/index.md)
- [ranked keywords](ranked_keywords/index.md)
- [related keywords](related_keywords/index.md)
<!-- /AUTO:child-links -->
