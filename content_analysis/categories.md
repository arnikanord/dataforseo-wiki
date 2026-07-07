---
type: Concept
title: Content analysis - Categories
description: Documentation for Content analysis - Categories
resource: https://docs.dataforseo.com/v3/content_analysis/categories
tags: [content_analysis, categories]
timestamp: 2026-07-05T18:59:06.149Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# List of Categories API (v3/content_analysis/categories)

This read-only endpoint retrieves the full list of Google-supported product and service categories used in the Content Analysis API. Calls to this endpoint are completely free of charge and do not deduct funds from your account balance.

### Base URL
`GET https://api.dataforseo.com/v3/content_analysis/categories`

### Key Return Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `category_code` | integer | Unique identifier code for the category. |
| `category_name` | string | Full name/label of the category. |
| `category_code_parent` | integer | The code of the direct parent (superordinate) category. |

### Constraints and Specifications
* **Authentication**: Requires Basic Authentication using your DataForSEO API-access credentials.
* **Format**: All requests must include the `Content-Type: application/json` header.
* **Pricing**: The billing cost for executing this API call is entirely free ($0.00).
