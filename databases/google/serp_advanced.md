---
type: Concept
title: Databases - Google - Serp advanced
description: Documentation for Databases - Google - Serp advanced
resource: https://docs.dataforseo.com/v3/databases/google/serp_advanced
tags: [databases, google, serp_advanced]
timestamp: 2026-07-05T19:32:38.215Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API returns advanced search engine results page (SERP) data, including comprehensive organic, paid, and specialized feature listings (such as AI overviews, maps, local packs, and shopping). It translates critical SEO metrics—including search volume, keyword difficulty, search intent, and traffic value—while supporting language and location-specific queries.

---

### Important Parameters

#### Request Parameters
* **`keyword`** (*string*, Required): The target search term formatted in UTF-8 encoding.
* **`location`** (*integer*, Required): Unique geographic identifier code (e.g., `2840` for United States). Obtainable via the `/v3/dataforseo_labs/locations_and_languages` endpoint.
* **`language`** (*string*, Required): Unique language code (e.g., `en` for English). Obtainable via the `/v3/dataforseo_labs/locations_and_languages` endpoint.

#### Response metrics & SERP Parameters
* **`keyword_info`** (*object*): Contains metric data for the query:
  * **`search_volume`** (*integer*): Average monthly searches on Google.
  * **`cpc`** (*float*): Historical cost-per-click USD value.
  * **`competition`** (*float*): Google Ads competition level (range `0` to `1` inclusive).
* **`serp_info`** (*object*): Contains metadata about the generated SERP:
  * **`keyword_difficulty`** (*integer*): Organic ranking difficulty scale from `0` to `100`.
  * **`item_types`** (*array*): Google SERP element types returned (e.g., `organic`, `paid`, `ai_overview`, `carousel`, `local_pack`).
* **`serp`** (*array*): List of actual SERP elements matching the detected item types, where each item details placement position, XPath, estimated traffic volume (`etv`), and traffic cost.
* **`search_intent_info`** (*object*):
  * **`main_intent`** (*string*): Dominant user search category (`informational`, `navigational`, `commercial`, or `transactional`).

---

### Constraints
* **Format Standards**: All timestamps in response updates and publishing dates are returned in standardized ISO 8601 format (`YYYY-MM-DDThh:mm:ss.sssssssZ`) or standard UTC (`yyyy-mm-dd hh-mm-ss +00:00`).
* **Value Bounds**: Metric values for `competition` are strictly limited between `0` and `1` (inclusive), while `keyword_difficulty` is calculated strictly on a logarithmic scale from `0` to `100`. 
* **Null Values**: Features not present in the processed SERP (such as `links`, `faq`, or historical `history` charts) are explicitly returned as `null`.
