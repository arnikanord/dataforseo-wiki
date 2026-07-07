---
type: Concept
title: Databases - Google - History - Keywords
description: Documentation for Databases - Google - History - Keywords
resource: https://docs.dataforseo.com/v3/databases/google/history/keywords
tags: [databases, google, history, keywords]
timestamp: 2026-07-05T19:33:55.712Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This historical Google Keyword database provides users with access to billions of search terms enriched with chronological search volume, competition, and search intent metrics. Available in JSON format, this resource supports historical analysis beginning from August 2021 (08-2021).

### Key Parameters

*   **`keyword`** (string, required): The target search term encoded in UTF-8.
*   **`location`** (integer, required): Unique identifier of the location (e.g., `2840` for the United States).
*   **`language`** (string, required): Unique identifier of the language (e.g., `"en"` for English).
*   **`keyword_info_history`** (object): Historical dataset keyed by month in `"YYYYMM"` format containing:
    *   `search_volume` (integer): Average monthly search volume.
    *   `competition` (float, `0` to `1`): Relative advertiser competition.
    *   `cpc` (float): Historical cost-per-click value in USD.
*   **`search_intent_info`** (object): Search intent classification containing `main_intent` (e.g., `informational`, `transactional`) and associated metadata.

### Constraints

*   **Format Limitation:** Available exclusively in JSON database format.
*   **Temporal Availability:** Historical keyword data is strictly limited to records starting from August 2021 (`08-2021`) onward.
*   **Metric Range:** The `competition` score is strictly bound between `0` and `1` (inclusive), while the `keyword_difficulty` rating operates on a logarithmic scale from `0` to `100`.
