---
type: Concept
title: Merchant - Google - Overview
description: Documentation for Merchant - Google - Overview
resource: https://docs.dataforseo.com/v3/merchant/google/overview
tags: [merchant, google, overview]
timestamp: 2026-07-05T19:05:31.336Z
---
<!-- AUTO:breadcrumbs -->
Up: [merchant overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Shopping API provides comprehensive e-commerce data from Google Shopping, including product listings, detailed product info, seller comparisons, seller ad URLs, and customer reviews. It emulates precise search engine, language, and location parameters to deliver accurate, non-personalized SERP results in either structured JSON (Advanced) or raw HTML formats.

### Important Parameters
* **`keyword`** *(string)*: The search term used to retrieve Google Shopping product listings.
* **`product_id`** *(string)*: The unique identifier of a product, required for retrieving specific product info, sellers, and reviews.
* **`language_code`** or **`language_name`** *(string)*: Sets the language for the search results.
* **`location_code`** or **`location_name`** *(string/integer)*: Sets the precise geographical location for the search emulation.
* **`postback_url` / `pingback_url`** *(string, optional)*: User-specified endpoints to receive results or task completion notifications automatically.
* **`$shop_ad_aclk`** *(string)*: The ad click parameter required specifically for the Google Shopping Sellers Ad URL endpoint.

### Constraints
* **Rate Limits**: Maximum of 2,000 total POST and GET API calls per minute; each POST call can contain a maximum of 100 tasks.
* **Integration Method**: Requires the Standard asynchronous method (separate POST to set tasks and GET to retrieve results) unless utilising postbacks.
* **Personalization**: User preferences, browser history, and other personalized search factors are ignored and omitted from the returned data.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [product info](product_info/index.md)
- [products](products/index.md)
- [reviews](reviews/index.md)
- [sellers](sellers/index.md)
<!-- /AUTO:child-links -->
