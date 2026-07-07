---
type: Concept
title: Business data - Business listings - Categories
description: Documentation for Business data - Business listings - Categories
resource: https://docs.dataforseo.com/v3/business_data/business_listings/categories
tags: [business_data, business_listings, categories]
timestamp: 2026-07-05T19:19:16.812Z
---
<!-- AUTO:breadcrumbs -->
Up: [business listings overview](overview.md) · [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The List of Categories for Business Listings API retrieves a comprehensive directory of top-performing business categories ranked by their total business count. This resource is completely free to call and helps developers map supported business sectors for targeted listings extraction.

---

### API Endpoint

- **HTTP Method:** `GET`
- **URI:** `https://api.dataforseo.com/v3/business_data/business_listings/categories`

---

### Constraints & Requirements

- **Authentication:** Requires `Basic Auth` HTTP header using your DataForSEO credentials (converted to Base64 format: `login:password`).
- **Content-Type:** Must be set to `application/json`.
- **Pricing:** Calls to this specific endpoint are free of charge ($0.00 USD).

---

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `status_code` | integer | Status identifier for the API response (e.g., `20000` for success). |
| `tasks` | array | Contains task-related metadata and payload. |
| `tasks[].result` | array | Array of objects holding the category data. |
| `tasks[].result[].category_name` | string | Full standardized name of the business category. |
| `tasks[].result[].business_count` | integer | Total number of businesses matching this category in the database. |
