---
type: Concept
title: Merchant - Amazon - Asin - Live - Advanced
description: Documentation for Merchant - Amazon - Asin - Live - Advanced
resource: https://docs.dataforseo.com/v3/merchant/amazon/asin/live/advanced
tags: [merchant, amazon, asin, live, advanced]
timestamp: 2026-07-05T19:02:26.612Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This Live Amazon ASIN Advanced endpoint provides a comprehensive list of ASINs and search engine result page (SERP) details assigned to different modifications of a product in real-time. It retrieves detailed product specifications, category mapping, localized/global reviews, and pricing options for a specified parent or variation ASIN.

---

### Endpoints and Headers
* **HTTP Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/merchant/amazon/asin/live/advanced`
* **Headers:**
  * `Authorization: Basic <credentials>` (Base64-encoded `login:password`)
  * `Content-Type: application/json`

---

### Key Request Parameters

| Parameter | Type | Required | Constraints / Description |
| :--- | :--- | :--- | :--- |
| `asin` | string | **Yes** | Unique Amazon product identifier (e.g., `"B0756FCPPN"`). |
| `location_name` | string | Optional\* | Search location name (e.g., `"United States"`). \*Required if `location_code` or `location_coordinate` is not set. |
| `location_code` | integer | Optional\* | Numeric location code (e.g., `2840`). \*Required if `location_name` or `location_coordinate` is not set. |
| `language_name` | string | Optional\* | Search language name (e.g., `"English (United States)"`). \*Required if `language_code` is not set. |
| `language_code` | string | Optional\* | Search language code (e.g., `"en_US"`). \*Required if `language_name` is not set. |
| `se_domain` | string | No | Custom Amazon domain (e.g., `"amazon.com"`). Defaults dynamically based on location/language. |

---

### Constraints
* **Rate Limit:** Up to 2,000 API calls per minute.
* **Payload Limit:** Each Live SERP API call can contain **only one task** in the POST array.
* **Payload Format:** Must be sent in valid UTF-8 JSON format.

<!-- AUTO:sibling-links -->
## Related methods

- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
