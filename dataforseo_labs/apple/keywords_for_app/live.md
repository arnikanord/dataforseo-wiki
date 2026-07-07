---
type: Concept
title: Dataforseo labs - Apple - Keywords for app - Live
description: Documentation for Dataforseo labs - Apple - Keywords for app - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/apple/keywords_for_app/live
tags: [dataforseo_labs, apple, keywords_for_app, live]
timestamp: 2026-07-05T18:42:56.320Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### App Store Keywords For App Live

This API endpoint retrieves a real-time list of keywords for which a specific target mobile application ranks on the App Store. It provides valuable application ranking metrics alongside essential search performance data—such as organic search volume—for each identified keyword.

#### Endpoint
`POST https://api.dataforseo.com/v3/dataforseo_labs/apple/keywords_for_app/live`

#### Key Parameters

*   `app_id` *(string, Required)*: The unique ID associated with the target application on the App Store (e.g., extracted from the URL, such as `835599320` for TikTok).
*   `location_name` or `location_code` *(Required)*: The geographical location context for search results. **Note:** Currently supports United States (`United States` or `2840`) only.
*   `language_name` or `language_code` *(Required)*: The user interface language of the searches. **Note:** Currently supports English (`English` or `en`) only.
*   `filters` *(array, Optional)*: Up to 8 logical filtering rules applying conditions to results (e.g., `["keyword_data.keyword_info.search_volume", ">=", 500]`).
*   `order_by` *(array, Optional)*: Dictates result sorting in ascending (`asc`) or descending (`desc`) order; supports a maximum of 3 custom sorting rules (defaults to `["keyword_data.keyword_info.search_volume,desc"]`).
*   `limit` *(integer, Optional)*: Limit on returned keywords. Default: `100`, Maximum: `1000`.

#### Constraints and Rate Limits
*   All parameters must be transmitted in a JSON-formatted POST payload body.
*   **Rate Limit:** Users are restricted to a maximum of 2,000 API calls per minute.
*   The API currently only supports the US location and English language configurations.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
