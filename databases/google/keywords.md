---
type: Concept
title: Databases - Google - Keywords
description: Documentation for Databases - Google - Keywords
resource: https://docs.dataforseo.com/v3/databases/google/keywords
tags: [databases, google, keywords]
timestamp: 2026-07-05T19:32:50.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Keyword Database provides access to billions of search terms compiled from Google Ads and Google SERPs, enriched with search volume trends, CPC data, keyword difficulty, and search intent indicators. Available in JSON and CSV formats, this database is updated monthly with historical search volume tracking spanning up to four years.

---

### Important Parameters

#### **Core Identifiers & Localization**
* **`keyword`** (string, Required): The target search term in UTF-8 encoding.
* **`location`** (integer, Required): Unique location code corresponding to regional targeting (e.g., `2840` for United States).
* **`language`** (string, Required): Unique language code for the selected location (e.g., `en`).

#### **Metrics (`keyword_info`)**
* **`search_volume`** (integer): Average monthly search volume rate.
* **`cpc`** (float): Average cost-per-click, calculated based on `high_top_of_page_bid`.
* **`competition`** (float): Relative Google Ads competition level represented as a float between `0` and `1`.
* **`competition_level`** (string): Paid search competition tier; values are restricted to `LOW`, `MEDIUM`, `HIGH`, or `null`.
* **`history`** (array): Monthly historical search volumes tracking the past 4 years.

#### **Keyword Insights (`extra` & `search_intent_info`)**
* **`keyword_difficulty`** (integer): Logarithmic score from `0` to `100` indicating the organic ranking difficulty.
* **`main_intent`** (string): Primary search intent; values are restricted to `informational`, `navigational`, `commercial`, or `transactional`.

---

### Constraints & Validation Rules
* **Autocorrect Fields**: The parameter `spell_type` strictly accepts only `did_you_mean`, `showing_results_for`, and `no_results_found_for`.
* **Database Updates**: Keyword databases are refreshed during the second half of each month following Google Ads’ update cycle.
* **Supported Regions**: Locations and languages utilized in the targeting parameters must align with DataForSEO’s supported locations list database.
