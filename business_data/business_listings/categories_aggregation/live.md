---
type: Concept
title: Business data - Business listings - Categories aggregation - Live
description: Documentation for Business data - Business listings - Categories aggregation - Live
resource: https://docs.dataforseo.com/v3/business_data/business_listings/categories_aggregation/live
tags: [business_data, business_listings, categories_aggregation, live]
timestamp: 2026-07-05T19:19:45.114Z
---
<!-- AUTO:breadcrumbs -->
Up: [business listings overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Business Listings Categories Aggregation endpoint returns aggregated data on related groups of business categories, including entity counts, top keywords, and service details for a given location or search query. This live API allows you to retrieve filtered listings and discover how entities are distributed across key business categories.

### Endpoint
`POST https://api.dataforseo.com/v3/business_data/business_listings/categories_aggregation/live`

### Important Parameters & Constraints

* **`categories`** *(array of strings, optional)*: Specify up to **10 business categories** to filter listings.
* **`location_coordinate`** *(string, optional)*: Coordinates formatted as `"latitude,longitude,radius"`. Maximum of 7 decimal digits for coordinates and a radius range of **1 to 100,000**.
* **`initial_dataset_filters`** *(array, optional)*: Custom query filtering rules supporting a **maximum of 8 filters** connected by logical operators (`and`, `or`).
* **`limit`** *(integer, optional)*: The maximum number of businesses to return. Defaults to `100` with a **maximum value of 1000**.
* **`internal_list_limit`** *(integer, optional)*: Limits the number of elements returned within internal aggregation arrays (such as top categories). Defaults to `10`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
