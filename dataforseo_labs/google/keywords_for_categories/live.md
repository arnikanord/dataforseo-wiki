---
type: Concept
title: Dataforseo labs - Google - Keywords for categories - Live
description: Documentation for Dataforseo labs - Google - Keywords for categories - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/keywords_for_categories/live
tags: [dataforseo_labs, google, keywords_for_categories, live]
timestamp: 2026-07-05T18:39:30.618Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Keywords for Categories API

This endpoint retrieves a comprehensive list of keyword ideas, monthly search volumes, trends, and cost-per-click (CPC) data mapped to specific product or service categories. It is designed to assist with SEO planning and Google Ads optimization by providing traffic and competition insights based on category-level queries.

## Endpoint
`POST  https://api.dataforseo.com/v3/dataforseo_labs/google/keywords_for_categories/live`

## Key Request Parameters

| Parameter | Type | Required | Constraints / Description |
| :--- | :--- | :--- | :--- |
| `category_codes` | Array (Integer) | **Yes** | Maximum 20 product/service category IDs per request. |
| `location_name` | String | *Conditionally* | Full name of the location (e.g., `United Kingdom`). Required if `location_code` is not sent. |
| `location_code` | Integer | *Conditionally* | Unique numeric identifier for the location. Required if `location_name` is not sent. |
| `language_name` | String | *Conditionally* | Full name of the language (e.g., `English`). Required if `language_code` is not sent. |
| `language_code` | String | *Conditionally* | Unique ISO language code (e.g., `en`). Required if `language_name` is not sent. |
| `category_intersection` | Boolean | No | If `true` (default), returns keywords found across all specified categories. If `false`, returns keywords found in any category. |
| `include_clickstream_data` | Boolean | No | If `true`, returns clickstream metrics and historical Bing normalized volumes (doubles the request price). |
| `limit` | Integer | No | Bounds returned results. Default: `100`. Max: `1000`. |
| `filters` | Array | No | Filter expression with up to 8 logical filter criteria (e.g., `[["keyword_info.search_volume",">",10], "and", ["keyword_info.competition_level","=","LOW"]]`). |

## Rate Limits and Usage Constraints
* **Rate Limits:** Supports up to 2000 API calls per minute with a maximum of 30 concurrent requests sent simultaneously.
* **Pagination:** Use `offset` (recommended up to 10,000 results) or `offset_token` (for processing result sets larger than 10,000 to avoid timeouts).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
