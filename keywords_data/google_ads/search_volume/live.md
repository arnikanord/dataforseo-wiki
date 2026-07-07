---
type: Concept
title: Keywords data - Google ads - Search volume - Live
description: Documentation for Keywords data - Google ads - Search volume - Live
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live
tags: [keywords_data, google_ads, search_volume, live]
timestamp: 2026-07-05T18:10:55.812Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This Live endpoint provides real-time search volume, monthly search trends, CPC, and competition data for keywords sourced from the Google Ads API. It supports historical data for up to four years and allows developers to analyze keywords with flexible targeting by region and language.

### API Endpoint
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/keywords_data/google_ads/search_volume/live`

### Most Important Parameters

#### Request Body (JSON Array)
* **`keywords`** *(array of strings, Required)*: Up to 1,000 keywords to analyze. Constraints: Max 80 characters per keyword; max 10 words per keyword phrase; lowercase conversion is applied automatically.
* **`location_code`** *(integer, Optional)*: Search engine location code (e.g., `2840` for US). If omitted, worldwide results are returned. Mutually exclusive with `location_name` and `location_coordinate`.
* **`language_code`** *(string, Optional)*: Search engine language code (e.g., `"en"`).
* **`date_from`** *(string, Optional)*: Starting date in `yyyy-mm-dd` format. Minimum date allowed is 4 years ago.
* **`date_to`** *(string, Optional)*: Ending date in `yyyy-mm-dd` format. Cannot extend past the previous calendar month.
* **`search_partners`** *(boolean, Optional)*: Set to `true` to include Google search partner networks. Default is `false`.

### Constraints
* **Rate Limits:** Maximum of 12 requests per minute per account for Google Ads Live endpoints, and up to 2,000 API calls per minute globally.
* **Keyword Symbols:** Certain special symbols, UTF characters, and emojis are restricted by Google Ads and cannot be processed.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
