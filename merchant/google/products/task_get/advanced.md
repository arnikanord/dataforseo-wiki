---
type: Concept
title: Merchant - Google - Products - Task get - Advanced
description: Documentation for Merchant - Google - Products - Task get - Advanced
resource: https://docs.dataforseo.com/v3/merchant/google/products/task_get/advanced
tags: [merchant, google, products, task_get, advanced]
timestamp: 2026-07-05T19:08:56.709Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Shopping Products API Description
This API retrieves detailed Search Engine Results Page (SERP) data from Google Shopping based on key parameters like search domain, location, and language. It structures diverse result configurations—including sponsored carousels, paid listings, organic SERP items, and related searches—into structured JSON objects containing pricing, delivery information, seller trust ratings, and unique product identifiers.

### Important Parameters & Constraints

* **`type`** (string, Required): Defines the search engine type.
* **`se_domain`** (string, Required): The target search engine domain (e.g., `google.com`).
* **`location_code`** (integer, Required): Specifies the geographic location for local pricing and delivery calculations.
* **`language_code`** (string, Required): Language code for localized results.
* **`datetime`** (string, Constraint): Returned timestamp formatted strictly in UTC as `yyyy-mm-dd hh-mm-ss +00:00`.
* **`item_types`** (array, Allowed Values): Contains restricted result types: `google_shopping_sponsored_carousel`, `google_shopping_paid`, `google_shopping_serp`, `google_shopping_carousel`, or `related_searches`.
* **`product_id` / `gid` / `data_docid`** (string, Constraint): Dynamic unique identifiers assigned by Google; may return `null`.
* **`special_offer_info.url` / `special_offer_info.domain`** (string, Deprecated): These fields are deprecated and will always return `null`.
* **`google_shopping_paid.url` / `google_shopping_serp.url`** (string, Deprecated): This merchant website link field is deprecated and will return `null`. Use `shop_ad_aclk` or `shopping_url` instead.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
