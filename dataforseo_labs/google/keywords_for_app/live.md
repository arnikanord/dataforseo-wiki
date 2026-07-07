---
type: Concept
title: Dataforseo labs - Google - Keywords for app - Live
description: Documentation for Dataforseo labs - Google - Keywords for app - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/keywords_for_app/live
tags: [dataforseo_labs, google, keywords_for_app, live]
timestamp: 2026-07-05T18:41:40.718Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a comprehensive list of keywords for which a target mobile application ranks on Google Play, along with its specific ranking positions and search volume data. It returns live, real-time results matched to the specified app package ID.

---

### Key Parameters

#### Request Body (JSON Array of Objects)
*   `app_id` *(string, Required)*: The unique ID of the mobile application on Google Play (e.g., `org.telegram.messenger`).
*   `location_name` or `location_code` *(Required)*: The target location for the search data. Currently restricted to **United States** (`location_name`) or **`2840`** (`location_code`).
*   `language_name` or `language_code` *(Required)*: The target language. Currently restricted to **English** (`language_name`) or **`en`** (`language_code`).
*   `filters` *(array, Optional)*: Custom filtering criteria for results (maximum of 8 filters, e.g., `["keyword_data.keyword_info.search_volume", ">=", 500]`).
*   `order_by` *(array, Optional)*: Results sorting rules (maximum of 3). Default is `["keyword_data.keyword_info.search_volume,desc"]`.
*   `limit` *(integer, Optional)*: The maximum number of returned keywords per request. Default: `100`; Maximum: `1000`.
*   `offset` *(integer, Optional)*: Number of initial results to skip. Default: `0`.

---

### Constraints & Limitations
*   **Location and Language Limits:** The API currently supports only the United States location and the English language. 
*   **Request Limits:** Up to 2,000 API calls can be submitted per minute. 
*   **Format requirements:** All POST request payloads must be strictly structure-encoded in JSON using UTF-8.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
