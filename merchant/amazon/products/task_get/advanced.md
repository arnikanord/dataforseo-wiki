---
type: Concept
title: Merchant - Amazon - Products - Task get - Advanced
description: Documentation for Merchant - Amazon - Products - Task get - Advanced
resource: https://docs.dataforseo.com/v3/merchant/amazon/products/task_get/advanced
tags: [merchant, amazon, products, task_get, advanced]
timestamp: 2026-07-05T19:04:46.013Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This API returns detailed structured data from Amazon Search Engine Results Pages (SERPs) based on search parameters like keyword, location, and language. It extracts product listings, delivery options, pricing, star ratings, and specialized Amazon widgets such as editorial recommendations, paid ads, and related searches.

---

### Important Parameters & Constraints

#### **Request Parameters**
* **`type`** (string, Required): The search engine type specified in the request.
* **`se_domain`** (string, Required): The specific Amazon search engine domain (e.g., `amazon.com`).
* **`location_code`** (integer, Required): Numerical ID representing the target location for the search.
* **`language_code`** (string, Required): Language identifier for the results.

#### **Key Response Elements & Constraints**
* **`item_types`** (array): Restricts returned elements to defined categories: `amazon_serp`, `amazon_paid`, `editorial_recommendations`, `top_rated_from_our_brands`, or `related_searches`.
* **`spell.type`** (string): Constraints for search autocorrection types include `did_you_mean`, `showing_results_for`, `no_results_found_for`, and `including_results_for`.
* **`items[].rating.rating_type`** (string): Allowed rating metrics are limited to `Max5`, `Percents`, or `CustomMax`.
* **`items[].delivery_info.delivery_price`** (object): Returns specific current and regular price values; set to `null` if free delivery is available.
* **`items[].labels`** (array/null): Contains Amazon badge elements like `"Audiobook"`; returns `null` if no special labels apply.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
