---
type: Concept
title: Databases - Google play - Serp advanced
description: Documentation for Databases - Google play - Serp advanced
resource: https://docs.dataforseo.com/v3/databases/google_play/serp_advanced
tags: [databases, google_play, serp_advanced]
timestamp: 2026-07-05T19:34:46.829Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Play SERPs Database

The Advanced Google Play SERPs Database provides structured access to millions of Google Play search engine result pages alongside critical application metadata. Designed for market research and ASO (App Store Optimization), this database delivers organic ranking parameters, pricing structures, ratings, and keyword search volumes.

#### Core Parameters & Constraints

*   **Format Constraint**: Available strictly in JSON format.
*   **Localisation Keys**: 
    *   `location` (Integer): Unique location identifier code (e.g., `2840` for United States).
    *   `language` (String): Supported language code for the target location (e.g., `en` for English).
*   **Keyword Objects**: Contains a primary `keyword` (UTF-8 encoded string) paired with `keyword_info` containing `search_volume` (Integer) and an ISO 8601 `time_update` timestamp.
*   **App Result Entities** (`google_play_search_organic`): Individual organic search results within the `serp` array require:
    *   `app_id` (String): Unique identifier of the targeting application.
    *   `rank_absolute` (Integer): Absolute position of the app on the SERP list.
    *   `rating` (Object): Average rating metadata containing `value` (Float) and a `rating_max` constraint limiting the value to 5.
    *   `price` (Object): Structured pricing containing properties such as `current` (Float), `currency` (String ISO code), and `is_free` (Boolean).
