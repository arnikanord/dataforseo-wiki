---
type: Concept
title: Keywords data - Dataforseo trends - Subregion interests - Live
description: Documentation for Keywords data - Dataforseo trends - Subregion interests - Live
resource: https://docs.dataforseo.com/v3/keywords_data/dataforseo_trends/subregion_interests/live
tags: [keywords_data, dataforseo_trends, subregion_interests, live]
timestamp: 2026-07-05T18:26:16.241Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### DataForSEO Trends Subregion Interests API

This endpoint provides geo-specific keyword popularity data from DataForSEO Trends across Google Search, Google News, and Google Shopping. It allows you to analyze and compare the localized interest levels of up to five keywords across different subregions.

---

### Important Parameters

#### `keywords` *(array, string)*
* **Required**
* Contains up to **5 keywords** to analyze.
* Avoid symbols, emojis, and special characters.

#### `location_name` or `location_code` *(string / integer)*
* **Optional**
* Used to specify the country for the trend data (defaults to global results if omitted).
* Use either `location_name` (e.g., `"United Kingdom"`) or `location_code` (e.g., `2840`), but not both.

#### `type` *(string)*
* **Optional** (Default: `"web"`)
* Specifies the source platform. Acceptable values: `"web"`, `"news"`, or `"ecommerce"` (Google Shopping).

#### `date_from` / `date_to` *(string)*
* **Optional**
* Sets the analysis time frame using the `"yyyy-mm-dd"` format.
* Historical minimum limits: `"2004-01-01"` for `"web"` and `"2008-01-01"` for other types.

---

### Constraints

* All requests must be sent as raw JSON payloads via POST.
* Rates are capped at a maximum of **2,000 API calls per minute** and up to **30 simultaneous requests**.
* Your account will be charged per request, regardless of the number of keywords included in the input query array.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
