---
type: Concept
title: Dataforseo labs - Amazon - Product competitors - Live
description: Documentation for Dataforseo labs - Amazon - Product competitors - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/amazon/product_competitors/live
tags: [dataforseo_labs, amazon, product_competitors, live]
timestamp: 2026-07-05T18:45:10.511Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of products that compete with a specified target ASIN in Amazon SERPs based on keyword intersections. It helps users identify product competitors in real-time for specific locations, languages, and SERP parameters.

---

### API Endpoint
**POST** `https://api.dataforseo.com/v3/dataforseo_labs/amazon/product_competitors/live`

---

### Important Parameters

| Parameter | Type | Required / Optional | Constraints & Notes |
| :--- | :--- | :--- | :--- |
| `asin` | string | **Required** | The unique Amazon identifier (ASIN) of the target product. |
| `location_name` | string | **Required\*** | Full name of the location (e.g., `United States`). \*Required if `location_code` is not set. Currently limited to US, Egypt, Saudi Arabia, and UAE. |
| `location_code` | integer | **Required\*** | Integer identifier for the location (e.g., `2840`). \*Required if `location_name` is not set. |
| `language_name` | string | **Required\*** | Full name of the language (e.g., `English`). \*Required if `language_code` is not set. |
| `language_code` | string | **Required\*** | Two-letter language code (e.g., `en`). \*Required if `language_name` is not set. |
| `limit` | integer | Optional | Maximum number of products in the results. Default: `100`. Max: `1000`. |
| `filters` | array | Optional | Array of matching criteria. Supports up to 8 logical filters (`and`/`or` with operators like `=`, `<`, `>`, `like`). |
| `order_by` | array | Optional | Sorting rules for the results. Maximum of 3 rules allowed (e.g., `["full_metrics.amazon_serp.pos_1,desc"]`). |

---

### Constraints & Limits
*   **Response Format:** Data must be sent as a UTF-8 encoded JSON payload inside a task array.
*   **Location Limits:** Currently supports the **United States**, **Egypt**, **Saudi Arabia**, and **United Arab Emirates** locations only.
*   **Rate Limits:** Up to **2,000 API calls per minute** and a maximum of **30 simultaneous requests**.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
