---
type: Concept
title: Dataforseo labs - Google - App intersection - Live
description: Documentation for Dataforseo labs - Google - App intersection - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/app_intersection/live
tags: [dataforseo_labs, google, app_intersection, live]
timestamp: 2026-07-05T18:42:04.915Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Play App Intersection Live API

This endpoint provides a list of keywords for which specified Google Play mobile applications rank within the same search engine results page (SERP). It allows mobile marketers and developers to identify overlapping organic search footprints and analyze competitive keyword intersections.

---

### Important Request Parameters

*   **`app_ids`** (Object, *Required*): Key-value pairs identifying the target applications on Google Play (e.g., `{"1": "org.telegram.messenger", "2": "com.zhiliaoapp.musically"}`). Accepts between 1 and 20 app IDs.
*   **`location_name`** or **`location_code`** (String/Integer, *Required*): Target geographic location. Currently restricted to the US (`United States` or `2840`).
*   **`language_name`** or **`language_code`** (String/String, *Required*): Target language. Currently restricted to English (`English` or `en`).
*   **`filters`** (Array, *Optional*): Array of up to 8 logical operations (e.g., `["keyword_data.keyword_info.search_volume", ">=", 500]`) to filter returned data.
*   **`limit`** (Integer, *Optional*): The maximum number of keywords to return. Defaults to `100`; maximum allowed is `1000`.

---

### Key Constraints and Limits

*   **Geographic & Language Limit:** Currently supports **US location** and **English language** only.
*   **App ID Limits:** You can send a maximum of **20** different app IDs in a single query.
*   **Sorting Constraints:** The optional `order_by` array supports a maximum of **3** sorting rules.
*   **Rate Limits:** Up to **2000** API calls per minute are allowed.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
