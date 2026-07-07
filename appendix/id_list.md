---
type: Concept
title: Appendix - Id list
description: Documentation for Appendix - Id list
resource: https://docs.dataforseo.com/v3/appendix/id_list
tags: [appendix, id_list]
timestamp: 2026-07-05T19:37:10.715Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### ID List API

This free endpoint retrieves a filtered list of task IDs and metadata created within a specified time range across various DataForSEO API paths. It is highly rate-limited to 10 calls per minute and allows fetching up to 1,000 tasks per request with optional metadata configuration.

#### API Endpoint
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/$path/id_list`
* **Dynamic Content ($path):** `serp`, `ai_optimization`, `keywords_data`, `domain_analytics`, `dataforseo_labs`, `backlinks`, `on_page`, `content_analysis`, `merchant`, `app_data`, `business_data`

#### Important Request Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `datetime_from` | string | **Yes** | Start time for results in UTC format (`yyyy-mm-dd hh-mm-ss +00:00`). Min start value is 1 month ago if `include_metadata` is `true`, or 6 months ago if `false`. |
| `datetime_to` | string | **Yes** | Finish time for results, must be greater than `datetime_from`. Min finish value is 1 month ago if `include_metadata` is `true`, or 6 months ago if `false`. |
| `include_metadata` | boolean | No | Includes the original POST payload parameters in the response. Default is `false`. Metadata is only available for tasks created within the last month. |
| `limit` | integer | No | Maximum number of task IDs to return. Defaults to `1000` (also the maximum limit). Minimum is `1`. |
| `offset` | integer | No | Offset in the results array. Default is `0`. Max is `100,000,000`. |
| `sort` | string | No | Sort by task execution time. Supported values: `asc` (default), `desc`. |
