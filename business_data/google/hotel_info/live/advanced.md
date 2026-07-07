---
type: Concept
title: Business data - Google - Hotel info - Live - Advanced
description: Documentation for Business data - Google - Hotel info - Live - Advanced
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_info/live/advanced
tags: [business_data, google, hotel_info, live, advanced]
timestamp: 2026-07-05T19:25:07.111Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [business data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Hotel Info Advanced API retrieves comprehensive, real-time structured data for specific hotels directly from the Google Hotels platform, including ratings, amenities, reviews, and pricing. It resolves localized and language-specific details by targeting unique hotel identifiers.

---

### Core Endpoint
*   **Method & URL:** `POST https://api.dataforseo.com/v3/business_data/google/hotel_info/live/advanced`
*   **Format:** JSON (UTF-8)

---

### Key Request Parameters & Constraints

| Parameter | Type | Required | Constraints / Notes |
| :--- | :--- | :--- | :--- |
| **`hotel_identifier`** | String | **Yes** | Unique Google Hotels identifier (e.g., `ChYIq6SB...`). |
| **`location_name`** | String | *Conditional* | Required if `location_code` or `location_coordinate` is omitted. |
| **`location_code`** | Integer | *Conditional* | Required if `location_name` or `location_coordinate` is omitted. |
| **`location_coordinate`** | String | *Conditional* | GPS coordinates format: `"latitude, longitude"`. Max 7 decimal places. |
| **`language_name`** | String | *Conditional* | Required if `language_code` is omitted (e.g., `English`). |
| **`language_code`** | String | *Conditional* | Required if `language_name` is omitted (e.g., `en`). |
| **`check_in`** | String | No | Format: `"yyyy-mm-dd"`. Must be $\ge$ today. Defaults to tomorrow's date. |
| **`check_out`** | String | No | Format: `"yyyy-mm-dd"`. Must be $>$ `check_in`. Maximum range between dates is **30 days**. |
| **`load_prices_by_dates`**| Boolean | No | If `true`, returns daily prices. **Charges double the base request cost**. |
| **`prices_date_range`** | String | No | Predefined date spans: `month`, `three_months`, `six_months`, `year`. Defaults to `month`. |

---

### API Constraints
*   **Rate Limits:** Up to **2,000 API calls per minute** can be requested.
*   **Max Request Size:** Up to **100 tasks** can be sent in a single bulk POST array (despite a limit of 2,000 requests per minute overall).

<!-- AUTO:sibling-links -->
## Related methods

- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
