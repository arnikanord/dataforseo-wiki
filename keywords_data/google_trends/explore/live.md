---
type: Concept
title: Keywords data - Google trends - Explore - Live
description: Documentation for Keywords data - Google trends - Explore - Live
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/explore/live
tags: [keywords_data, google_trends, explore, live]
timestamp: 2026-07-05T18:25:11.038Z
---
<!-- AUTO:breadcrumbs -->
Up: [google trends overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides real-time search popularity and trend metrics directly from the 'Explore' feature of Google Trends. By returning results instantly within a single POST request, it eliminates the need to coordinate separate query setup and data retrieval steps.

### Important Parameters

*   **`keywords`** (array, *Required*): An array of 1 to 5 keywords (minimum 2 characters, maximum 100 characters per keyword) to analyze.
*   **`location_name`** / **`location_code`** (string/integer, *Optional*): The target search engine location (e.g., `"United States"` or `2840`); returns global results if both are omitted.
*   **`type`** (string, *Optional*): The Google category source. Supported values: `web` (default), `news`, `youtube`, `images`, or `froogle`.
*   **`time_range`** (string, *Optional*): Preset time windows such as `past_hour`, `past_30_days`, `past_5_years`, or `2004_present`.
*   **`date_from`** / **`date_to`** (string, *Optional*): Custom timeframe filters formatted as `"yyyy-mm-dd"`. If specified, they override the `time_range` parameter.
*   **`item_types`** (array, *Optional*): Specify targeted components to speed up execution. Allowed values: `"google_trends_graph"`, `"google_trends_map"`, `"google_trends_topics_list"`, and `"google_trends_queries_list"`.

### Constraints & Limits

*   **Rate Limits:** Limited to a maximum of 250 Live requests per minute across your system before encountering rate-limit errors.
*   **Global Capacity Cap:** Subject to a collective daily limit of 500,000 requests across all DataForSEO Google Trends API endpoints and all global users.
*   **Historical Data Thresholds:** Historical tracking is limited to `2004-01-01` onward for the `web` search type, and `2008-01-01` onward for all other search types (`news`, `youtube`, `images`, `froogle`).
*   **Keyword Constraints:** Special characters (`< > | \ " - + = ~ ! : * ( ) [ ] { }`) are prohibited. Additionally, requests targeting `google_trends_topics_list` and `google_trends_queries_list` elements are restricted to a maximum of **1 keyword** in the request array.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
