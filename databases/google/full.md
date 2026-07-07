---
type: Concept
title: Databases - Google - Full
description: Documentation for Databases - Google - Full
resource: https://docs.dataforseo.com/v3/databases/google/full
tags: [databases, google, full]
timestamp: 2026-07-05T19:33:20.410Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation defines the schema for a Google Search Database endpoint, retrieving detailed keyword performance metrics and structured Search Engine Results Page (SERP) feature data. It provides granular SEO and PPC parameters, including organic rank data, search intent, and structural elements for modern SERP components like AI Overviews, Carousel units, and Local Packs.

---

### Key Parameters & Constraints

#### Request / Core Parameters
* **`keyword`** (string, Required): The target search term in UTF-8 encoding.
* **`location`** (integer, Required): Unique location identifier code (e.g., `2840` for United States).
* **`language`** (string, Required): Unique language code corresponding to the location (e.g., `en` for English).

#### Keyword Metrics (`keyword_info` & `extra`)
* **`search_volume`** (integer): Approximate average monthly search volume on Google.
* **`cpc`** (float): Cost-per-click in USD, historically referenced from Google Ads' top-of-page bids.
* **`competition`** (float): Relative advertiser competition score bound between `0` and `1` (inclusive).
* **`keyword_difficulty`** (integer): Logarithmic rank-difficulty index ranging strictly from `0` to `100`.
* **`main_intent`** (string): Primary search intent classified as `informational`, `navigational`, `commercial`, or `transactional`.

#### SERP Structure (`serp_info`)
* **`item_types`** (array of strings): Types of features present on the SERP (e.g., `organic`, `paid`, `ai_overview`, `local_pack`, `featured_snippet`).
* **`rank_absolute`** (integer): Absolute layout position of a specific element within the parsed SERP.
* **`etv`** (float): Estimated Traffic Volume, calculated dynamically as `CTR * Search Volume`.
