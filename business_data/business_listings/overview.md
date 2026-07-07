---
type: Concept
title: Business data - Business listings - Overview
description: Documentation for Business data - Business listings - Overview
resource: https://docs.dataforseo.com/v3/business_data/business_listings/overview
tags: [business_data, business_listings, overview]
timestamp: 2026-07-05T19:18:51.312Z
---
<!-- AUTO:breadcrumbs -->
Up: [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Business Listings API retrieves real-time data on business entities listed on Google Maps, including contacts, ratings, hours, and addresses, as well as category aggregations. This Live-only API supports custom filtration to deliver instant, refined datasets based on specified locations and categories.

### Important Parameters
* **`categories`** *(array/string)*: The specific business categories to filter results by.
* **`location`** *(string/integer)*: The target geographical area or location code for the search.
* **`filters`** *(array, optional)*: Custom filtration parameters used to narrow down the retrieved dataset.
* **`order_by`** *(string, optional)*: Sorting parameters to organize the returned listings.
* **`limit`** *(integer, optional)*: Specifies the number of business listing results to retrieve.

### Constraints
* **Rate Limits**: A maximum of 2,000 API calls per minute is allowed by default.
* **Retrieval Method**: Supports only the **Live** method of data retrieval (requires a single, direct request for instant results; asynchronous POST/GET queues are not supported).

<!-- AUTO:child-links -->
## Pages in this section

- [categories](categories.md)
- [filters](filters.md)
- [locations](locations.md)
- [categories aggregation](categories_aggregation/index.md)
- [search](search/index.md)
<!-- /AUTO:child-links -->
