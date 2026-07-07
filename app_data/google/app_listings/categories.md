---
type: Concept
title: App data - Google - App listings - Categories
description: Documentation for App data - Google - App listings - Categories
resource: https://docs.dataforseo.com/v3/app_data/google/app_listings/categories
tags: [app_data, google, app_listings, categories]
timestamp: 2026-07-05T19:14:16.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google App Listings Categories API

This endpoint retrieves a comprehensive list of game and app categories currently supported by Google Play. Calling this endpoint allows users to identify specific categories and see the exact count of app listings indexed within each category.

---

### Endpoint Details
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/app_data/google/app_listings/categories`
*   **Authentication:** Basic Auth (using your DataForSEO credentials)

---

### Constraints & Pricing
*   **Price:** 0.00 USD (This endpoint is free of charge).
*   **Rate Limits:** Standard DataForSEO API rate limits apply to GET requests.

---

### Important Response Parameters

The API returns a JSON response containing a `tasks` array. The key fields inside the `result` element of each task include:

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks[].result[].category` | string | The official name of the supported Google Play app category. |
| `tasks[].result[].count` | integer | The total number of individual app listings classified under this Google Play category. |
