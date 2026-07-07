---
type: Concept
title: Databases - Amazon - Products
description: Documentation for Databases - Amazon - Products
resource: https://docs.dataforseo.com/v3/databases/amazon/products
tags: [databases, amazon, products]
timestamp: 2026-07-05T19:34:26.012Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves details and search engine result page (SERP) data for products listed on Amazon based on a designated keyword, location, and language. It structures returned search items into distinct types including organic results, paid ads, editorial recommendations, top-rated brand products, and related searches.

### Most Important Parameters

#### Request Parameters
* **`keyword`** (string) • **Required** • The search term to query on Amazon (UTF-8 encoded).
* **`location`** (integer) • **Required** • Unique location identifier code (e.g., `2840` for United States).
* **`language`** (string) • **Required** • Unique language code corresponding to the location (e.g., `en` for English).

#### Response Parameters & Schema
* **`keyword_info`** (object) • Contains the keyword's parsed search metrics.
  * `search_volume` (integer): Est. average monthly search volume on Amazon.
* **`serp_info`** (object) • Overview metrics of the returned SERP results.
  * `se_results_count` (integer): Total absolute number of results found on the SERP.
  * `item_types` (array of strings): Types of results located (e.g., `amazon_serp`, `amazon_paid`, `editorial_recommendations`, `top_rated_from_our_brands`, `related_searches`).
* **`serp`** (array of objects) • Individual blocks returned in the search results. Key fields within items:
  * `type` (string): Identifies the block type (e.g., `amazon_serp`, `amazon_paid`).
  * `data_asin` (string): Unique product identifier on Amazon (ASIN).
  * `price_from` / `price_to` (float): Pricing bounds for the item.
  * `delivery_info` (object): Delivery details including `delivery_price` (null if free).
  * `rank_absolute` (integer): Absolute visibility index position on the SERP page.

---

### Constraints & Formats
* **Localization:** Location and language codes must match valid pairs obtainable from the `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages` lookup endpoint.
* **Date-Time Formats:** Chronological fields (like `time_update` and `previous_updated_time`) strictly use the **ISO 8601** format: `YYYY-MM-DDThh:mm:ss.sssssssZ`.
* **Currency:** Normalized strictly according to **ISO 4217** (e.g., `USD`, `EUR`).
