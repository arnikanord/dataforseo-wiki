---
type: Concept
title: Databases - App store - Serp advanced
description: Documentation for Databases - App store - Serp advanced
resource: https://docs.dataforseo.com/v3/databases/app_store/serp_advanced
tags: [databases, app_store, serp_advanced]
timestamp: 2026-07-05T19:35:05.715Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The App Store SERPs Database provides comprehensive organic search engine results page (SERP) data and related application details from the App Store. This structured dataset is delivered exclusively in JSON format and contains detailed performance metrics, search volumes, and ranking coordinates for millions of indexed keywords.

---

### Important Parameters

* **`keyword`** (string)  
  *The search term being queried, formatted in UTF-8 encoding.*
* **`location`** (integer)  
  *A unique numerical identifier representing the geographic region of the query (e.g., `2840` for the United States).*
* **`language`** (string)  
  *A unique language code mapping to the supported languages of the specified location (e.g., `en`).*
* **`keyword_info`** (object)  
  *Contains primary performance metrics, including monthly `search_volume` and `time_update`.*
* **`serp_info`** (object)  
  *Metadata concerning the search engine results, featuring the absolute target page source `check_url`, count of items returned, and aggregate result counts.*
* **`serp`** (array of objects)  
  *Contains the organic items returned (`type = app_store_search_organic`) along with ranking, developer meta information (`app_id`, `url`, `icon`), average user ratings, and structural pricing structures.*

---

### Constraints

* **Output Format**: The database is available exclusively in JSON format.
* **Rating Type Boundaries**: The nested rating parameter object enforces a `rating_type` restricted to `"Max5"`, with `rating_max` mathematically capped at `5`.
* **Value Limitations**: The fields `votes_count` will return `null` within this data schema context.
* **DateTime Standard**: All timestamp records (`time_update`) must conform to the ISO 8601 extended specification format (`YYYY-MM-DDThh:mm:ss.sssssssZ`).
