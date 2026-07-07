---
type: Concept
title: Keywords data - Google trends - Categories
description: Documentation for Keywords data - Google trends - Categories
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/categories
tags: [keywords_data, google_trends, categories]
timestamp: 2026-07-05T18:24:06.424Z
---
<!-- AUTO:breadcrumbs -->
Up: [google trends overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Trends Categories API

This API retrieves the complete, hierarchical list of search categories supported by Google Trends. It allows developers to identify valid category codes and map their parent-child relationships for precise trend analysis.

#### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/google_trends/categories`

#### Important Constraints & Pricing
* **Pricing:** This API is completely free of charge (your account will not be billed).
* **Authentication:** Requires Basic Authentication using your DataForSEO credentials (`login:password` encoded in Base64).
* **Headers:** `Content-Type: application/json` is required.

#### Key Response Parameters
The API returns a JSON object containing a `tasks` array. Inside each task, the `result` array contains the following key fields:

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `category_code` | integer | Unique identifier for the Google Trends category. |
| `category_name` | string | Name of the Google Trends category. |
| `category_code_parent` | integer | The ID of the parent category, enabling hierarchical data structures (returns null/0 for root categories). |
