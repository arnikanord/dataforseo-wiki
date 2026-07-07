---
type: Concept
title: Merchant - Amazon - Products - Live - Advanced
description: Documentation for Merchant - Amazon - Products - Live - Advanced
resource: https://docs.dataforseo.com/v3/merchant/amazon/products/live/advanced
tags: [merchant, amazon, products, live, advanced]
timestamp: 2026-07-05T19:05:06.201Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Amazon Products Live Advanced API

This API retrieves real-time Amazon Search Engine Results Page (SERP) data, including organic listings, paid advertisements, editorial recommendations, and related searches. It allows users to track product rankings, prices, ratings, and delivery options based on customizable localized search domains and locations.

### Important Parameters

* **`type`** (string)  
  Specifies the search engine type in the POST request.
* **`se_domain`** (string)  
  The specific Amazon search engine domain (e.g., `amazon.com`, `amazon.co.uk`) used for the query.
* **`location_code`** (integer)  
  The localized geographical code used to retrieve location-specific delivery pricing and product availability.
* **`items`** (array)  
  An array containing returned Amazon products and associated search elements such as `amazon_serp`, `amazon_paid`, and `editorial_recommendations`.
* **`data_asin`** (string)  
  The unique Amazon Standard Identification Number (ASIN) dynamically assigned by Amazon for product identification.

### Constraints

* **Date Format constraint**: The `datetime` field is strictly returned in UTC format: `“yyyy-mm-dd hh-mm-ss +00:00”`.
* **String decoding**: The plus character (`+`) in queries will be automatically decoded to a space character.
* **Predefined Element Types**: Autocorrection spell types are limited to `did_you_mean`, `showing_results_for`, `no_results_found_for`, and `including_results_for`.
* **Delivery Price Nullability**: `delivery_price` will return `null` if free shipping is available for the specified location.

<!-- AUTO:sibling-links -->
## Related methods

- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
