---
type: Concept
title: Dataforseo labs - Google - Top searches - Live
description: Documentation for Dataforseo labs - Google - Top searches - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/top_searches/live
tags: [dataforseo_labs, google, top_searches, live]
timestamp: 2026-07-05T18:40:10.519Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Top Searches API retrieves high-volume keywords alongside Google Ads metrics, search intent, and historical SERP data from the DataForSEO database containing over 7 billion keywords. To bypass pagination and timeout limits when extracting large datasets, you can chain consecutive requests using a unique, stateless `offset_token` returned in each response.

---

### Method and Endpoint
* **HTTP Method:** `POST`
* **Endpoint:** `https://api.dataforseo.com/v3/dataforseo_labs/google/top_searches/live`

---

### Important Parameters

| Parameter | Type | Required/Optional | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `location_name` | string | **Conditional** | Full name of the location (e.g., `United States`). Required if `location_code` is not set. |
| `location_code` | integer | **Conditional** | Unique numerical code of the location (e.g., `2840`). Required if `location_name` is not set. |
| `language_name` | string | **Conditional** | Full name of the language (e.g., `English`). Required if `language_code` is not set. |
| `language_code` | string | **Conditional** | Two-letter language code (e.g., `en`). Required if `language_name` is not set. |
| `offset_token` | string | Optional | Unique token used to fetch subsequent keyword batches. **Constraint:** If specified, all other query parameters (except `limit`) are ignored. |
| `limit` | integer | Optional | Maximum number of keywords returned per request. Default: `1000`. Maximum: `1000`. |
| `include_clickstream_data` | boolean | Optional | Injects clickstream-based search metrics. **Constraint:** Enabling this doubles the request cost. Default: `false`. |
| `filters` | array | Optional | Array of up to 8 logical filtering conditions (e.g., `[["keyword_info.search_volume",">",100]]`). |
| `order_by` | array | Optional | Sorting rules. Maximum of 3 rules allowed (e.g., `["keyword_info.search_volume,desc"]`). |

---

### Constraints & Rate Limits
* **Rate Limits:** Maximum of 2,000 API calls per minute; up to 30 simultaneous concurrent requests.
* **Payload Format:** All request payloads must be strictly structured inside a generic JSON POST array.
* **Offset Limit:** Standard numeric `offset` parameters are only recommended for retrieving up to 10,000 results; for any operations larger than this, the `offset_token` must be used.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
