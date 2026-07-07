---
type: Concept
title: Databases - Google - History - Serp advanced
description: Documentation for Databases - Google - History - Serp advanced
resource: https://docs.dataforseo.com/v3/databases/google/history/serp_advanced
tags: [databases, google, history, serp_advanced]
timestamp: 2026-07-05T19:33:52.717Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API provides comprehensive historical search engine results page (SERP) and keyword performace data from Google. It allows users to retrieve detailed monthly historical metrics, keyword difficulty, search volume, search intent, and structural layout analyses of SERP elements (such as organic results, paid ads, maps, and AI Overviews) for targeted locations and languages.

### Core Parameters
*   `keyword` (string, required): The target search term encoded in UTF-8.
*   `location` (integer, required): Unique identifier code of the target location (e.g., `2840` for United States), discoverable via the locations endpoint.
*   `language` (string, required): Unique identifier code of the target language (e.g., `en` for English).

### Key Constraints & Data Values
*   **Dates**: Dates inside the historical objects use the `YYYYMM` format (e.g., `"202109"`). Timestamps use the ISO 8601 UTC format.
*   **Ad Bid Metrics**: Cost-Per-Click (`cpc`) is returned in USD and derived from Google Ads' `high_top_of_page_bid` values.
*   **Keyword Difficulty**: Provided on a logarithmic scale from `0` to `100`.
*   **Competition Level**: Relative paid search competition value restricted to `LOW`, `MEDIUM`, `HIGH`, or `null`.
*   **Search Intent**: Classified strictly into `informational`, `navigational`, `commercial`, or `transactional`.
