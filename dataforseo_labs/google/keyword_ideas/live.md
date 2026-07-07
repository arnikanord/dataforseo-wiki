---
type: Concept
title: Dataforseo labs - Google - Keyword ideas - Live
description: Documentation for Dataforseo labs - Google - Keyword ideas - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/keyword_ideas/live
tags: [dataforseo_labs, google, keyword_ideas, live]
timestamp: 2026-07-05T18:37:45.929Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
The Keyword Ideas endpoint returns relevant search terms that share product or service categories with your specified seed keywords. This API provides critical search metrics for each suggested keyword including monthly search volume, 12-month trends, competition levels, and average cost-per-click (CPC). 

---

### Important Request Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `keywords` | Array | **Yes** | Up to 200 seed keywords in UTF-8 encoding. |
| `location_name` | String | **Conditional** | Full name of the target location; required if `location_code` is not set (e.g., `"United Kingdom"`). |
| `location_code` | Integer | **Conditional** | Unique location identifier; required if `location_name` is not set (e.g., `2840`). |
| `language_name` | String | No | Full name of the language (e.g., `"English"`). Defaults to the location's most prominent language if left empty. |
| `language_code` | String | No | Unique language identifier (e.g., `"en"`). Defaults to the location's most prominent language if left empty. |
| `closely_variants` | Boolean | No | If `true`, returns phrase-match variants. If `false` (default), returns broad-match variants. |
| `include_clickstream_data`| Boolean | No | If `true`, includes clickstream metrics. **Note: Enabling this doubles the request cost.** |
| `filters` | Array | No | Apply up to 8 filtering metrics (e.g., `["keyword_info.search_volume", ">", 10]`). |
| `limit` | Integer | No | Maximum number of results to retrieve. Default is `700`; maximum is `1000`. |
| `offset_token` | String | No | Token used to bypass request timeouts when fetching more than 10,000 results. |

---

### Key Constraints & Limits
* Solicits payload in **JSON format (UTF-8 encoding)** via **POST** requests only.
* **Rate Limits:** Maximum of 2,000 API calls per minute, with a limit of 30 simultaneous concurrent requests.
* **Filtering Limitation:** Results cannot be filtered by the `relevance` metric.
* **Sorting Limitation:** You can specify a maximum of 3 sorting properties in the `order_by` array.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
