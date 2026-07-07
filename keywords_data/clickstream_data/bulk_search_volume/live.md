---
type: Concept
title: Keywords data - Clickstream data - Bulk search volume - Live
description: Documentation for Keywords data - Clickstream data - Bulk search volume - Live
resource: https://docs.dataforseo.com/v3/keywords_data/clickstream_data/bulk_search_volume/live
tags: [keywords_data, clickstream_data, bulk_search_volume, live]
timestamp: 2026-07-05T18:27:45.730Z
---
<!-- AUTO:breadcrumbs -->
Up: [clickstream data overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
The Bulk Clickstream Search Volume API provides clickstream-based search volume and historical search volume metrics for up to 1,000 keywords in a single Live request. It enables developers to retrieve local historical search volume data spanning up to 12 months for precise SEO and search behavior analysis.

---

### Endpoint
*   **Method:** `POST`
*   **URL:** `https://api.dataforseo.com/v3/keywords_data/clickstream_data/bulk_search_volume/live`
*   **Content-Type:** `application/json` (UTF-8)

---

### Constraints & Rate Limits
*   **Payload Constraints:** Maximum of 1,000 keywords per request. Each keyword must be at least 3 characters long and is automatically converted to lowercase.
*   **Rate Limits:** Up to 2,000 API calls per minute, with a maximum of 30 simultaneous requests.
*   **Special Character Restrictions:** Certain UTF symbols, emojis, and special characters are not allowed in keywords.

---

### Important Request Parameters

| Field Name | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `keywords` | array | **Yes** | An array of target keywords (max: 1000 items, min length: 3 chars per item, lowercase format only). |
| `location_name` | string | **Conditional** | Full name of the location (e.g., `United Kingdom`). Required if `location_code` is not provided. |
| `location_code` | integer | **Conditional** | Numeric location identifier (e.g., `2840`). Required if `location_name` is not provided. |
| `tag` | string | No | User-defined task identifier for tracking purposes (max: 255 characters). |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
