---
type: Concept
title: Merchant - Amazon - Overview
description: Documentation for Merchant - Amazon - Overview
resource: https://docs.dataforseo.com/v3/merchant/amazon/overview
tags: [merchant, amazon, overview]
timestamp: 2026-07-05T19:00:51.314Z
---
<!-- AUTO:breadcrumbs -->
Up: [merchant overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Amazon Merchant API retrieves localized Amazon product listings, ASIN data, and seller information based on specific search terms or product identifiers. It emulates exact target locations while ignoring personalized user search histories to deliver clean, objective search results.

### Key Parameters
*   **`keyword`**: The product name or search term used to retrieve listings.
*   **`location`**: The physical location parameter used to emulate geographically accurate search results.
*   **`language`**: The specific language setting for the product search.
*   **`pingback_url` / `postback_url`**: Optional callback URLs used to receive notifications or payload data directly upon task completion.

### Constraints
*   **Rate Limits**: A maximum of 2,000 combined POST and GET API calls per minute is permitted.
*   **Batch Size**: Each individual POST request can contain a maximum of 100 tasks.
*   **Data Retrieval**: Supports the Standard method only (requires separate POST and GET requests; no real-time synchronous retrieval).
*   **Feature Availability**: The Amazon Reviews endpoint is temporarily unavailable.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [asin](asin/index.md)
- [products](products/index.md)
- [sellers](sellers/index.md)
<!-- /AUTO:child-links -->
