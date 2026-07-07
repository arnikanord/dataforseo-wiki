---
type: Concept
title: Dataforseo labs - Google - Historical keyword data - Live
description: Documentation for Dataforseo labs - Google - Historical keyword data - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/historical_keyword_data/live
tags: [dataforseo_labs, google, historical_keyword_data, live]
timestamp: 2026-07-05T18:38:57.027Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves historical Google keyword data starting from August 2021, including metrics like search volume, CPC, competition values, and overall search volume trends. The data is compiled monthly from the Google Ads API and updated automatically as the source renews its datasets.

---

### API Endpoint
* **HTTP Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/dataforseo_labs/google/historical_keyword_data/live`
* **Format:** JSON (UTF-8 encoding)

---

### Constraints & Rate Limits
* **Rate Limits:** Maximum of 2,000 API calls per minute; up to 30 requests may be sent simultaneously.
* **Format Requirements:** All request bodies must be sent as a JSON array (`[...]`).
* **Authentication:** Requires Basic Authentication using credentials from your DataForSEO account.

---

### Key Request Parameters

| Parameter | Type | Required | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `keywords` | Array of strings | **Yes** | Max 700 keywords per request; max 80 characters and 10 words per phrase. | List of search queries to target. Values are converted to lowercase. |
| `location_name` | String | **Conditional** | Required if `location_code` is not sent. | The full name of the target location (e.g., `"United States"`). |
| `location_code` | Integer | **Conditional** | Required if `location_name` is not sent. | The unique ID of the target location (e.g., `2840`). |
| `language_name` | String | **Conditional** | Required if `language_code` is not sent. | The full name of the language (e.g., `"English"`). |
| `language_code` | String | **Conditional** | Required if `language_name` is not sent. | The two-letter ISO language code (e.g., `"en"`). |
| `tag` | String | No | Max 255 characters. | User-defined identifier returned in the response to track tasks. |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
