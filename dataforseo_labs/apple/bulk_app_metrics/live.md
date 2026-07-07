---
type: Concept
title: Dataforseo labs - Apple - Bulk app metrics - Live
description: Documentation for Dataforseo labs - Apple - Bulk app metrics - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/apple/bulk_app_metrics/live
tags: [dataforseo_labs, apple, bulk_app_metrics, live]
timestamp: 2026-07-05T18:42:30.624Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves real-time organic ranking metrics, search volumes, and keyword distributions for up to 1,000 App Store applications in a single POST request. It is designed to provide bulk performance analytics specifically for iOS mobile applications ranking in the United States.

---

### Important Parameters

*   **`app_ids`** (array of strings, *Required*): An array of unique App Store application identifiers (e.g., `"835599320"`). You can submit a maximum of **1,000** IDs per request.
*   **`location_name`** or **`location_code`** (string/integer, *Required*): The location for which you want to retrieve metrics. Currently, this endpoint only supports the US location (`"United States"` or code `2840`).
*   **`language_name`** or **`language_code`** (string, *Required*): The language for the search queries. Currently, this endpoint only supports English (`"English"` or code `"en"`).
*   **`tag`** (string, *Optional*): A custom task identifier (maximum 255 characters) that will be returned in the response to help match tasks with results.

---

### Constraints

*   **Regional Limit**: The endpoint is restricted to the **United States** (`location_code: 2840`) and **English** (`language_code: "en"`) only.
*   **Request Volumetrics**: A maximum of **1,000 app IDs** can be queried per individual POST payload.
*   **Rate Limits**: Users are permitted a maximum of **2,000 API calls per minute**.
*   **Format restriction**: All payloads must be transmitted in UTF-8 encoded **JSON** format.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
