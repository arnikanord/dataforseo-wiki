---
type: Concept
title: Databases - Bing - Keywords
description: Documentation for Databases - Bing - Keywords
resource: https://docs.dataforseo.com/v3/databases/bing/keywords
tags: [databases, bing, keywords]
timestamp: 2026-07-05T19:34:15.821Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Bing Keyword Database provides access to millions of search terms with enriched historical and real-time search engine metrics directly from Bing. Delivered in JSON format, this database lists search volume history, current search volume, CPC, and competition levels localized by region and language.

### Most Important Parameters

*   **`keyword`** (string, required): The target search term encoded in UTF-8.
*   **`location`** (integer, required): The unique numeric identifier (e.g., `2840` for the United States) representing the target geographic market.
*   **`language`** (string, required): The unique language code (e.g., `en` for English) associated with the target location.
*   **`keyword_info`** (array): Contains core keyword metrics including:
    *   **`search_volume`** (integer): Average monthly search volume on Bing.
    *   **`competition`** (float): Relative advertiser competition score between `0` and `1`.
    *   **`cpc`** (float): Average historical Cost-Per-Click in USD.
    *   **`history`** (array): Monthly search trends spanning the past 4 years.

### Constraints

*   **Regional CPC & Competition Limits:** The fields `cpc` and `competition` will only contain active values for the following countries: Germany (DE), France (FR), Australia (AU), Canada (CA), United Kingdom (UK), and the United States (US). For other locations, these values are not populated.
*   **Location and Language Pairings:** Available query locations and language combinations must strictly match the validated options returned by the dedicated locations endpoint: `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`.
