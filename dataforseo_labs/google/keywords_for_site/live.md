---
type: Concept
title: Dataforseo labs - Google - Keywords for site - Live
description: Documentation for Dataforseo labs - Google - Keywords for site - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/keywords_for_site/live
tags: [dataforseo_labs, google, keywords_for_site, live]
timestamp: 2026-07-05T18:36:44.821Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Keywords For Site API

The Keywords For Site endpoint retrieves a comprehensive list of keyword ideas relevant to a specified domain, leveraging the Google Ads API and DataForSEO's SERP database. Each returned keyword includes performance metrics such as monthly search volume, cost-per-click (CPC), competition level, search intent, and 12-month search trends.

---

### Important Request Parameters

| Parameter | Type | Required | Description | Constraints / Default |
| :--- | :--- | :--- | :--- | :--- |
| `target` | string | **Yes** | Target website domain name. | Must omit `https://`. |
| `location_name` | string | **Yes** *(if no ID)* | Full name of the location (e.g., `United Kingdom`). | Required if `location_code` is not set. |
| `location_code` | integer | **Yes** *(if no name)*| Unique location identifier (e.g., `2840`). | Required if `location_name` is not set. |
| `language_name` / `code`| string | No | Full name or 2-letter code of the language. | Defaults to the location's most prominent language if left empty. |
| `include_clickstream_data`| boolean | No | Includes clickstream-based search metrics. | Default: `false`. **Note:** Enabling this doubles the request cost. |
| `limit` | integer | No | Maximum number of keywords to return. | Default: `100` \| Max: `1000`. |
| `offset_token` | string | No | Token used to safely retrieve paginated results over 10,000 records. | When specified, all other parameters besides `limit` are ignored. |
| `filters` | array | No | Array of filtering rules (e.g., `["keyword_info.search_volume", ">", 0]`). | Max 8 filters. Cannot filter by `relevance`. |
| `order_by` | array | No | Results sorting rules (e.g., `["relevance,desc"]`). | Max 3 rules. Default: `["relevance,desc"]`. |

---

### Key Constraints & API Limits

* **Format:** All requests must be sent as UTF-8 encoded JSON payload via HTTP POST. 
* **Rate Limits:** Maximum of 2,000 API calls per minute; up to 30 requests can be sent simultaneously.
* **Authentication:** Requires Basic Authentication utilizing your DataForSEO API credentials.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
