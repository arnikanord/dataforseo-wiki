---
type: Concept
title: Merchant - Amazon - Asin - Live - Html
description: Documentation for Merchant - Amazon - Asin - Live - Html
resource: https://docs.dataforseo.com/v3/merchant/amazon/asin/live/html
tags: [merchant, amazon, asin, live, html]
timestamp: 2026-07-05T19:02:41.205Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Amazon ASIN HTML API

This live endpoint retrieves raw, structured HTML data from Amazon product pages on a real-time basis based on a specific product identifier (ASIN). It allows users to target local markets with highly customizable location-specific and language-specific queries.

---

### Important Parameters

*   **`asin`** *(string, Required)*: The unique Amazon Standard Identification Number used to identify the target product.
*   **Location Parameters** *(one of the following is Required)*:
    *   `location_name` *(string)*: The full name of the localized search engine location.
    *   `location_code` *(integer)*: The numeric code representing the target geographic location.
    *   `location_coordinate` *(string)*: Latitude, longitude, and radius coordinates formatted as `"latitude,longitude,radius"`.
*   **Language Parameters** *(one of the following is Required)*:
    *   `language_name` *(string)*: The full display name of the search language.
    *   `language_code` *(string)*: The character code designating the language (e.g., `en_GB`).
*   **`se_domain`** *(string, Optional)*: Custom Amazon country domain (e.g., `amazon.fr`, `amazon.co.uk`) to override the system's automated region matching.
*   **`tag`** *(string, Optional)*: A custom tracking identifier (maximum 255 characters) returned in the response payload.

---

### Constraints

*   **Rate Limits**: You can send up to 2000 API calls per minute.
*   **Task Limit**: Each Live SERP API request can contain exactly **one task** in the payload array.
*   **Input Encoded Format**: All data must be submitted in the JSON format with UTF-8 character encoding.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
