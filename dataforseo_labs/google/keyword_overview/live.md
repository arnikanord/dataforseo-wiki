---
type: Concept
title: Dataforseo labs - Google - Keyword overview - Live
description: Documentation for Dataforseo labs - Google - Keyword overview - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/keyword_overview/live
tags: [dataforseo_labs, google, keyword_overview, live]
timestamp: 2026-07-05T18:38:30.615Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Keyword Overview API

This endpoint retrieves comprehensive Google keyword data, including cost-per-click (CPC), competition metrics, search volume, search intent, and backlink statistics based on Google Ads API data. It allows users to query multiple keywords for specific locations and languages with the option to include expanded SERP and clickstream metrics.

#### Key Parameters

* **`keywords`** (*array of strings*, Required): An array of up to 700 keywords. Each keyword has a maximum limit of 80 characters and 10 words. 
* **`location_name`** / **`location_code`** (*string* / *integer*, Required): The geographic target. You must specify either the full location name (e.g., `"United Kingdom"`) or its corresponding code (e.g., `2840`).
* **`language_name`** / **`language_code`** (*string* / *string*, Required): The language target. You must specify either the full language name (e.g., `"English"`) or its corresponding code (e.g., `"en"`).
* **`include_serp_info`** (*boolean*, Optional): If set to `true`, returns detailed search engine results page (SERP) metadata including results count and available SERP features. Default is `false`.
* **`include_clickstream_data`** (*boolean*, Optional): If set to `true`, returns supplementary clickstream search volumes, age distributions, and gender distributions. **Note:** Enabling this doubles the request cost. Default is `false`.

#### Constraints & Domain Limits

* **Rate Limits:** Maximum of 2,000 API calls per minute and a maximum of 30 concurrent requests.
* **Format:** All requests must be sent as a UTF-8 encoded JSON array via the `POST` method.
* **Pricing & Billing:** Charges are applied per keyword returned in the results; keywords omitted due to a lack of database records are not billed.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
