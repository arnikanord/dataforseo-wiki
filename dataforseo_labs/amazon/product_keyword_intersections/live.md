---
type: Concept
title: Dataforseo labs - Amazon - Product keyword intersections - Live
description: Documentation for Dataforseo labs - Amazon - Product keyword intersections - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/amazon/product_keyword_intersections/live
tags: [dataforseo_labs, amazon, product_keyword_intersections, live]
timestamp: 2026-07-05T18:43:35.832Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides a list of keywords for which the target products (specified by their ASINs) intersect within Amazon Search Engine Results Pages (SERPs). It allows users to identify shared keyword visibility and performance among competitor products in localized Amazon search markets.

### Endpoint
`POST https://api.dataforseo.com/v3/dataforseo_labs/amazon/product_keyword_intersections/live`

### Key Parameters & Constraints

*   **`asins`** (Object, *Required*): An object mapping custom keys to Amazon product ASINs. Maximum limit is **20 ASINs** per request.
*   **`location_name` / `location_code`** (*Required*): Must specify either location name (e.g., `"United States"`) or numerical code (e.g., `2840`). Note that this endpoint currently only supports the **US, Egypt, Saudi Arabia, and UAE** locations.
*   **`language_name` / `language_code`** (*Required*): Must specify either language name (e.g., `"English"`) or code (e.g., `"en"`).
*   **`intersection_mode`** (String, *Optional*): Determines how results are merged. Accepted values are `union` or `intersect` (default).
*   **`limit`** (Integer, *Optional*): The maximum number of keywords to return. Defaults to `100` with a maximum threshold of `1000`.
*   **`filters`** (Array, *Optional*): Allows logical operations to filter results. A maximum of **8 filters** can be applied per request.
*   **`order_by`** (Array, *Optional*): Defines the sorting rules for the results. Up to **3 sorting rules** can be set simultaneously; defaults to `["intersections,desc"]`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
