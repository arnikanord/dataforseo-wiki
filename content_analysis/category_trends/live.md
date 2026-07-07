---
type: Concept
title: Content analysis - Category trends - Live
description: Documentation for Content analysis - Category trends - Live
resource: https://docs.dataforseo.com/v3/content_analysis/category_trends/live
tags: [content_analysis, category_trends, live]
timestamp: 2026-07-05T19:00:36.205Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Content Analysis – Category Trends API

The Category Trends API provides historical and trend data on content citations inside a specified target category over a defined date range. It allows users to analyze social and web sentiment, domain distributions, and geographic details associated with specific category citations.

### Important Parameters

*   `category_code` (integer) – **Required** The unique target category identifier used to scope the trend data.
*   `date_from` (string) – **Required** The starting date for the historical time range (format: `"yyyy-mm-dd"`, minimum value: `2022-10-31`).
*   `date_to` (string) – *Optional* The ending date for the time range (defaults to current date; format: `"yyyy-mm-dd"`).
*   `date_group` (string) – *Optional* Grouping interval for results; accepts `day`, `week`, or `month` (default: `month`).
*   `initial_dataset_filters` (array) – *Optional* Custom filtering parameters (maximum of 8 filters) using logical and comparison operators to refine the scope of returned data.

### Constraints

*   **API Rate Limit:** A maximum of 2,000 API calls per minute is permitted.
*   **Payload Format:** Requests must be sent as UTF-8 encoded JSON arrays containing up to 2,000 task objects per batch.
*   **Historical Data:** Data is strictly restricted to historical records beginning no earlier than `2022-10-31`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
