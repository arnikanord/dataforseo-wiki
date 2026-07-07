---
type: Concept
title: Dataforseo labs - Apple - App intersection - Live
description: Documentation for Dataforseo labs - Apple - App intersection - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/apple/app_intersection/live
tags: [dataforseo_labs, apple, app_intersection, live]
timestamp: 2026-07-05T18:43:20.902Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of keywords for which specified iOS mobile applications rank within the same App Store Search Engine Results Page (SERP). It helps developers and marketers identify shared keyword targeting and visibility overlaps among up to 20 Apple App Store competitor apps.

---

### Key Details & Constraints
* **Endpoint URL:** `POST https://api.dataforseo.com/v3/dataforseo_labs/apple/app_intersection/live`
* **Rate Limits:** Up to 2,000 API calls per minute.
* **Geographic Constraints:** Currently supports the **United States** location and **English** language only.

---

### Important Request Parameters

| Parameter | Type | Required / Optional | Constraints & Description |
| :--- | :--- | :--- | :--- |
| `app_ids` | object | **Required** | A map containing App Store numeric IDs (e.g., `{"1": "686449807", "2": "382617920"}`). Allows a minimum of 1 and a **maximum of 20** app IDs. |
| `location_name` | string | **Required**\* | Full name of the target location. Must be `United States`. \*(Required if `location_code` is not set). |
| `location_code` | integer | **Required**\* | Numeric location code. Must be `2840`. \*(Required if `location_name` is not set). |
| `language_name` | string | **Required**\* | Full name of the language. Must be `English`. \*(Required if `language_code` is not set). |
| `language_code` | string | **Required**\* | Short language code. Must be `en`. \*(Required if `language_name` is not set). |
| `filters` | array | *Optional* | Array of filtering rules (e.g., `["keyword_data.keyword_info.search_volume", ">=", 500]`). Supports logical operators; **maximum of 8 filters** per request. |
| `order_by` | array | *Optional* | Sorting rules and direction (e.g., `["keyword_data.keyword_info.search_volume,desc"]`). **Maximum of 3 sorting rules** can be specified. |
| `limit` | integer | *Optional* | Max keywords returned. Default: `100`. **Maximum: `1000`**. |
| `offset` | integer | *Optional* | Offset in the results array. Default: `0`. |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
