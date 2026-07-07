---
type: Concept
title: Keywords data - Google ads - Keywords for site - Live
description: Documentation for Keywords data - Google ads - Keywords for site - Live
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_site/live
tags: [keywords_data, google_ads, keywords_for_site, live]
timestamp: 2026-07-05T18:12:01.109Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of keywords relevant to a specified domain or page, including metrics such as search volume, bid estimations, competition levels, and historical search volume trends. Up to 2,000 highly targeted keyword suggestions can be obtained in real-time in response to a single request.

---

### Endpoints and HTTP Methods
* **POST** `https://api.dataforseo.com/v3/keywords_data/google_ads/keywords_for_site/live`

---

### Important Request Parameters

| Parameter | Type | Required / Optional | Constraints & Description |
| :--- | :--- | :--- | :--- |
| `target` | string | **Required** | The target domain name or the complete URL of the target page. |
| `target_type` | string | Optional | Determines the search depth; accepted values are `site` (entire domain) or `page` (specific webpage). Default is `page`. |
| `location_name` | string | Optional | Full name of the search engine location (e.g., `London,England,United Kingdom`). Mutually exclusive with search location code and coordinates. |
| `location_code` | integer | Optional | Search engine location code (e.g., `2840` for United States). Mutually exclusive with location name and coordinates. |
| `location_coordinate` | string | Optional | GPS coordinates formatted as `"latitude,longitude"`. Mutually exclusive with location name and code. |
| `language_name` | string | Optional | Full name of the search engine language (e.g., `English`). |
| `language_code` | string | Optional | Code of the search engine language (e.g., `en`). |
| `search_partners` | boolean | Optional | Set to `true` to include search partner networks. Default is `false`. |
| `date_from` | string | Optional | Starting date range in `"yyyy-mm-dd"` format. Accepts search history up to 4 years old. |
| `date_to` | string | Optional | Ending date range in `"yyyy-mm-dd"` format. Cannot be greater than yesterday's date. |
| `sort_by` | string | Optional | Sorts results by `relevance`, `search_volume`, `competition_index`, `low_top_of_page_bid`, or `high_top_of_page_bid` in descending order. Default is `relevance`. |

---

### Constraints
* **Rate Limits:** No more than **12 requests per minute** per account using Google Ads Live endpoints. 
* **Payload Constraints:** All POST data must be strictly formatted in JSON (UTF-8 encoding). 
* **Data Limits:** Provides a maximum of 2,000 keyword suggestions per API call.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
