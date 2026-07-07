---
type: Concept
title: Keywords data - Bing - Keywords for keywords - Live
description: Documentation for Keywords data - Bing - Keywords for keywords - Live
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keywords_for_keywords/live
tags: [keywords_data, bing, keywords_for_keywords, live]
timestamp: 2026-07-05T18:19:35.411Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves real-time keyword suggestions from Bing Ads based on a list of specified target seed keywords. It functions as a synchronous "Live" method, delivering instant search volume, CPC, and competition results in a single POST request without requiring separate task creation and retrieval calls.

### Endpoint
`POST https://api.dataforseo.com/v3/keywords_data/bing/keywords_for_keywords/live`

### Important Parameters

#### Required Parameters (Inputs)
*   `keywords` (array of strings): A list of **up to 200 keywords** (max 100 characters per keyword) to generate suggestions for.
*   **Geotargeting** (Must provide exactly one):
    *   `location_name` (string): Full name of the search engine location (e.g., `"United States"`).
    *   `location_code` (integer): Google-specific location code (e.g., `2840`).
    *   `location_coordinate` (string): GPS coordinates in standard format (e.g., `"52.6178549,-155.352142"`).
*   **Language** (Must provide exactly one):
    *   `language_name` (string): Full name of the supported language (`English`, `French`, or `German`).
    *   `language_code` (string): Two-letter code of the supported language (`en`, `fr`, or `de`).

#### Optional Parameters
*   `keywords_negative` (array of strings): Exclude **up to 200 terms** from appearing in the results.
*   `sort_by` (string): Sort results by `search_volume`, `cpc`, `competition`, or `relevance` (default is `relevance`).
*   `device` (string): Filter volumes by desktop/tablet/mobile device. Choices: `all` (default), `mobile`, `desktop`, `tablet`.
*   `date_from` / `date_to` (string): Specify customized date ranges in `"yyyy-mm-dd"` format (supports up to 24 months of historical data).

### Constraints
*   **Payload Volumes:** The API accepts a maximum of 2,000 requests per minute.
*   **Input Limits:** Each request accepts a maximum of 200 seed keywords and returns up to 3,000 overall suggestions.
*   **Payload Format:** Sent via JSON format using UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
