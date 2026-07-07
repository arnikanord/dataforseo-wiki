---
type: Concept
title: App data - Apple - Categories
description: Documentation for App data - Apple - Categories
resource: https://docs.dataforseo.com/v3/app_data/apple/categories
tags: [app_data, apple, categories]
timestamp: 2026-07-05T19:14:45.906Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](overview.md) · [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Apple App Categories API

This endpoint retrieves the complete list of supported App Store categories available within the DataForSEO App Data API. Using this resource allows developers to correctly map and query application categories for subsequent App Store data requests.

---

### API Endpoint Information

* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/app_data/apple/categories`
* **Authentication:** Basic Access Authentication (System Credentials)
* **Pricing/Cost:** Free (Account will not be charged)

---

### Important Parameters & Constraints

* **Headers:** 
  * `Authorization`: Requires a `Basic` base64-encoded credentials string (`login:password`).
  * `Content-Type`: Must be set to `application/json`.
* **Rate Limits & Constraints:** Standard DataForSEO general status and task-specific status codes apply (e.g., success is indicated by standard status code `20000`). No path or query parameters are accepted for this endpoint.

---

### Response Structure Highlights

The JSON response contains an envelope containing a `tasks` array. Key payload fields include:

* **`tasks`** `[array]`: Contains metadata about the processed API task.
  * **`result`** `[array]`: Contains the requested payload objects.
    * **`categories`** `[array]`: A list containing all available App Store category objects.
