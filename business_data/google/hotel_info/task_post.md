---
type: API Endpoint
title: Business data - Google - Hotel info - Task post
description: Documentation for Business data - Google - Hotel info - Task post
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_info/task_post
tags: [business_data, google, hotel_info, task_post]
timestamp: 2026-07-05T19:23:44.813Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Hotel Info Tasks API Description
This API creates tasks to retrieve rich, structured hotel details directly from the Google Hotels platform, including service descriptions, amenities, localization details, ratings, and prices. It supports task queueing via POST requests, with results accessible asynchronously via postback/pingback URLs or manual polling.

---

### Important Parameters

| Parameter | Type | Required / Optional | Description |
| :--- | :--- | :--- | :--- |
| `hotel_identifier` | string | **Conditional** | The unique identifier of a hotel entity on Google; required if `keyword` is not specified. |
| `keyword` | string | **Conditional** | The name of the hotel entity; required if `hotel_identifier` is not specified. (Max 700 characters). |
| `location_name` | string | **Conditional** | Full name of the search engine location (e.g., `London,England,United Kingdom`); required if code/coordinates are omitted. |
| `location_code` | integer | **Conditional** | Search engine location code (e.g., `2840`); required if name/coordinates are omitted. |
| `location_coordinate` | string | **Conditional** | Latitude and longitude coordinates in `"latitude,longitude"` format; required if name/code are omitted. |
| `language_name` | string | **Conditional** | Full name of the language (e.g., `English`); required if `language_code` is omitted. |
| `language_code` | string | **Conditional** | Language code (e.g., `en`); required if `language_name` is omitted. |
| `check_in` / `check_out` | string | Optional | Stay dates formatted as `"yyyy-mm-dd"`. Default check-in is tomorrow; max range is 30 days. |
| `load_prices_by_dates` | boolean | Optional | If `true`, includes date-specific hotel stay prices. **Doubles the cost of the request**. |

---

### API Constraints & Limits
* Solicits data strictly using the **POST** method at: `https://api.dataforseo.com/v3/business_data/google/hotel_info/task_post`
* **Rate Limits:** Maximum of **2,000 API calls per minute**, with no more than **100 tasks permitted per individual POST request**.
* **Payload Encoding:** Must be sent in JSON format with UTF-8 encoding.
* **Server Timeouts:** If utilizing `postback_url` or `pingback_url`, your server must respond within **10 seconds** or the connection will abort.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
