---
type: Concept
title: App data - Apple - App listings - Categories
description: Documentation for App data - Apple - App listings - Categories
resource: https://docs.dataforseo.com/v3/app_data/apple/app_listings/categories
tags: [app_data, apple, app_listings, categories]
timestamp: 2026-07-05T19:18:16.301Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves a comprehensive list of all supported Apple App Store categories along with the volume of app listings within each category. The API returns the data in a JSON structure and is completely free of charge.

### API Endpoint

* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/app_data/apple/app_listings/categories`

### Key Constraints & Requirements

* **Authentication:** Requires HTTP Basic Authentication using your DataForSEO credentials (converted to Base64 in the header).
* **Content Type:** `application/json`
* **Cost:** Free (your account balance will not be charged for calling this endpoint).

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `status_code` | integer | Status code of the request (e.g., `20000` for success). |
| `tasks` | array | Contains task metadata and execution details. |
| `result` | array | The core payload containing categories found in the `tasks` array. |
| `result[].category` | string | The name of the supported Apple App Store category. |
| `result[].count` | integer | The number of app listings recorded under the specified category. |
