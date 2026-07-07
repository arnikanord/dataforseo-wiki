---
type: Concept
title: Dataforseo trends - Overview
description: Documentation for Dataforseo trends - Overview
resource: https://docs.dataforseo.com/v3/dataforseo_trends/overview
tags: [dataforseo_trends, overview]
timestamp: 2026-07-05T18:25:21.441Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO Trends API provides real-time insights into keyword popularity trends over time, by region, and by demographic breakdown across Google Search, Google News, and Google Shopping. Acting as a reliable alternative to Google Trends, it uses a proprietary algorithm that combines content popularity with anonymous user web behavior data.

### Important Parameters
*   `keywords` (Array): A list of search terms to analyze and compare.
*   `type` / Endpoint Selection: Specifies the type of trend data to retrieve (`explore`, `subregion_interests`, `demography`, or `merged_data`).
*   `location` (String/Integer): The target region or subregion to filter the popularity data.
*   `time_range` (String): The specific timeframe over which to measure keyword popularity.

### Constraints
*   **Keyword Limit:** You can compare a maximum of five keywords per API request.
*   **Rate Limits:** Supported only via the Live method with a maximum throughput of 2,000 API calls per minute.
*   **Datasources:** Currently restricted to Google Search, Google News, and Google Shopping trends.

<!-- AUTO:child-links -->
## Pages in this section

_No child pages recorded._
<!-- /AUTO:child-links -->
