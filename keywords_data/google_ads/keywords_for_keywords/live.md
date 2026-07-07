---
type: Concept
title: Keywords data - Google ads - Keywords for keywords - Live
description: Documentation for Keywords data - Google ads - Keywords for keywords - Live
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_keywords/live
tags: [keywords_data, google_ads, keywords_for_keywords, live]
timestamp: 2026-07-05T18:13:20.533Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides relevant keyword suggestions and essential keyword data from Google Ads based on up to 20 specified terms. It delivers real-time search volume, competition metrics, and historical data spanning up to four years in a single POST request.

---

### Important Parameters

| Parameter | Type | Required/Optional | Description |
| :--- | :--- | :--- | :--- |
| `keywords` | Array | **Required** | An array of up to 20 seed keywords (max 80 characters each) to retrieve suggestions for. |
| `location_name` | String | Optional | The full name of the target search engine location (e.g., `"London,England,United Kingdom"`). Cannot be used alongside `location_code` or `location_coordinate`. |
| `location_code` | Integer | Optional | The specific numeric search engine location code (e.g., `2840`). |
| `date_from` | String | Optional | Starting date of the time range (`"yyyy-mm-dd"`) going back up to 4 years. Defaults to the past 12 months. |
| `date_to` | String | Optional | Ending date of the time range (`"yyyy-mm-dd"`). Defaults to yesterday's date. |
| `sort_by` | String | Optional | Sorts results by `relevance`, `search_volume`, `competition_index`, `low_top_of_page_bid`, or `high_top_of_page_bid` in descending order. Default is `relevance`. |

---

### Constraints

* **Rate Limits:** No more than **12 requests per minute** per account using Google Ads Live endpoints (with a global endpoint limit of 2,000 API calls per minute).
* **Payload Limits:** Maximum of **20 keywords** can be sent in the `keywords` array per task.
* **Character Restrictions:** Certain characters and symbols (e.g., UTF symbols, emojis) are forbidden in keyword parameters. 
* **Data Limits:** Provides up to **20,000 keyword suggestions** in response to a single request.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
