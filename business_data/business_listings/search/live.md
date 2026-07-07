---
type: Concept
title: Business data - Business listings - Search - Live
description: Documentation for Business data - Business listings - Search - Live
resource: https://docs.dataforseo.com/v3/business_data/business_listings/search/live
tags: [business_data, business_listings, search, live]
timestamp: 2026-07-05T19:19:36.116Z
---
<!-- AUTO:breadcrumbs -->
Up: [business listings overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Business Listings Search API (Live)

The Live Business Listings Search API retrieves detailed information about local businesses listed on Google Maps for targeted categories and locations, including coordinates, operating hours, and customer ratings. It serves as a real-time retrieval tool to fetch up-to-date business contact details, available services, and GMB attributes.

#### Important Parameters & Constraints

*   **`categories`** (Array, Optional): Specifies up to 10 business categories (e.g., `["pizza_restaurant"]`) to restrict the search.
*   **`location_coordinate`** (String, Optional): GPS coordinates and search radius defined in the `"latitude,longitude,radius"` format (e.g., `"53.476225,-2.243572,10"`). Latitude/longitude allow up to 7 decimal places; radius must be between `1` and `100000` km.
*   **`filters`** (Array, Optional): Supports a maximum of 8 search filters using logical operators (such as `>`, `=`, `regex`, `like`) structured in arrays (e.g., `["rating.value", ">", 3]`).
*   **`order_by`** (Array, Optional): Up to 3 parameters used to sort results in ascending (`asc`) or descending (`desc`) order.
*   **`limit`** (Integer, Optional): Controls the maximum number of returned businesses per request. Default is `100`, maximum is `1000`.
*   **`offset_token`** (String, Optional): A pagination token returned in the previous response used to fetch successive blocks of results when gathering over 10,000 entities. Utilizing `offset_token` requires keeping all other request parameters identical to the original call.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
