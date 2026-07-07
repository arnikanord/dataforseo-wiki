---
type: Concept
title: Keywords data - Dataforseo trends - Merged data - Live
description: Documentation for Keywords data - Dataforseo trends - Merged data - Live
resource: https://docs.dataforseo.com/v3/keywords_data/dataforseo_trends/merged_data/live
tags: [keywords_data, dataforseo_trends, merged_data, live]
timestamp: 2026-07-05T18:26:46.003Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### DataForSEO Trends Merged Data API

This endpoint provides web behavior and popularity data for up to five keywords across Google Search, Google News, and Google Shopping. It delivers a comprehensive breakdown of keyword popularity over time, as well as subregional interest comparisons and demographic insights by age and gender.

#### Endpoint Information
- **Method & HTTP Request:** `POST https://api.dataforseo.com/v3/keywords_data/dataforseo_trends/merged_data/live`
- **Format:** JSON (UTF-8 encoding)
- **Limits:** 
  - Up to 2,000 API calls per minute
  - Maximum of 30 concurrent request tasks

---

#### Important Request Parameters

| Parameter | Type | Required | Constraints & Description |
| :--- | :--- | :--- | :--- |
| **`keywords`** | Array | **Yes** | Maximum of **5 keywords** per array. Special characters and emojis should be avoided. |
| **`location_name`** | String | No | Full name of search engine location (e.g., `"United Kingdom"`). *Do not combine with `location_code`.* |
| **`location_code`** | Integer| No | Specific location code (e.g., `2840`). *Do not combine with `location_name`.* |
| **`type`** | String | No | Category type. Allowed values: `web` (default), `news`, `ecommerce`. |
| **`date_from`**| String | No | Start date format: `"yyyy-mm-dd"`. Earliest allowed: `2004-01-01` for `web` type; `2008-01-01` for all other types. |
| **`date_to`** | String | No | End date format: `"yyyy-mm-dd"`. Defaults to today's date. |
| **`time_range`**| String | No | Pre-defined time presets (ignored if `date_from`/`date_to` are set). Allowed values: `past_4_hours`, `past_day`, `past_7_days`, `past_30_days`, `past_90_days`, `past_12_months`, `past_5_years`. |
| **`tag`** | String | No | Custom identifier for task tracking (maximum 255 characters). |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
