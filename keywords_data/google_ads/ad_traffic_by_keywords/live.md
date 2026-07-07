---
type: Concept
title: Keywords data - Google ads - Ad traffic by keywords - Live
description: Documentation for Keywords data - Google ads - Ad traffic by keywords - Live
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/ad_traffic_by_keywords/live
tags: [keywords_data, google_ads, ad_traffic_by_keywords, live]
timestamp: 2026-07-05T18:14:30.728Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint provides real-time estimates for Google Ads performance metrics (including clicks, custom cost, and average CPC) based on a specified list of keywords and custom bids. It is designed to evaluate exact market search demand and campaign traffic potential over a selected forecast period.

### Key API Information
- **HTTP Method:** `POST`
- **Endpoint:** `https://api.dataforseo.com/v3/keywords_data/google_ads/ad_traffic_by_keywords/live`
- **Rate Limit:** Maximum of 12 requests per minute per account for Google Ads Live endpoints.

---

### Important Request Parameters

| Parameter | Type | Required/Optional | Constraints & Details |
| :--- | :--- | :--- | :--- |
| `keywords` | array | **Required** | Up to 1,000 keywords per request. Max 80 characters and 10 words per phrase. Converted to lowercase. Emojis and certain symbols are prohibited. |
| `bid` | integer | **Required** | The maximum custom bid you are willing to pay for an ad. Sets the target price to capture and calculate predictive traffic metrics. |
| `match` | string | **Required** | Keywords match-type. Allowed values: `exact`, `broad`, `phrase`. |
| `location_name` /<br>`location_code` /<br>`location_coordinate` | string /<br>integer /<br>string | Optional | Provide only **one** of these parameters to target geographical regions. If omitted, results return global (worldwide) data. |
| `date_from` / `date_to` | string | Optional | Date format `"yyyy-mm-dd"`. Specify both to set a custom future forecasting range. Min value for `date_from` is tomorrow’s date. |
| `date_interval` | string | Optional | Alternative to explicit dates. Choose from `next_week`, `next_month`, or `next_quarter`. Defaults to `next_month`. |

---

### Key Performance Constraints & Response Notes
- **Deprecated Metrics:** The fields `impressions`, `ctr`, and `search_partners` are deprecated and will always return `null` or `false` in the response payload.
- **Bulk Data Delivery:** Google Ads returns aggregated bulk traffic estimates for the entire campaign (all keywords combined) rather than purely isolated individual keyword profiles.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
