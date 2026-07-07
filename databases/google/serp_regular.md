---
type: Concept
title: Databases - Google - Serp regular
description: Documentation for Databases - Google - Serp regular
resource: https://docs.dataforseo.com/v3/databases/google/serp_regular
tags: [databases, google, serp_regular]
timestamp: 2026-07-05T19:32:35.124Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The Regular Google SERP Database provides access to millions of standard organic and paid Google search results, featured snippets, and comprehensive keyword metrics. Designed for SEO and PPC analysis, this database is available in JSON and CSV formats and delivers structured data on search intent, competition levels, and direct search engine URLs.

---

### Important Parameters

* **`keyword`** (string, required)  
  The target search term in UTF-8 encoding.
* **`location`** (integer, required)  
  The unique location identifier code (e.g., `2840` for the United States).
* **`language`** (string, required)  
  The unique language identifier code (e.g., `en` for English).
* **`serp`** (array, required)  
  Contains structured data on identified SERP elements, highlighting organic, paid, and featured snippet placements.
* **`keyword_info`** (object, optional)  
  Nested metadata holding details on search volume, historical metrics, CPC, and competition levels.
* **`search_intent_info`** (object, optional)  
  Categorized user intent metadata, classifying the keyword's primary objective as informational, navigational, commercial, or transactional.

---

### Constraints

* **Supported Element Types:** The `serp.type` field only returns three specific element classes: `organic`, `paid`, and `featured_snippet`.
* **Position Omissions:** Advanced SERP features and rich snippets matching other categories are omitted from `rank_absolute` in this "Regular" database; the "Advanced SERP Database" must be used to retrieve them.
* **Competition Ranges:** The `keyword_info.competition` metric is strictly bound to a float value between `0.0` and `1.0` (inclusive).
* **Time Format:** All updated timestamps (`time_update`, `last_updated_time`) conform to the strict ISO 8601 format: `YYYY-MM-DDThh:mm:ss.sssssssZ`.
