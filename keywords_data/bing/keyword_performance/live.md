---
type: Concept
title: Keywords data - Bing - Keyword performance - Live
description: Documentation for Keywords data - Bing - Keyword performance - Live
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_performance/live
tags: [keywords_data, bing, keyword_performance, live]
timestamp: 2026-07-05T18:20:36.215Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides real-time statistics on Bing keyword performance, including ad positions, clicks, impressions, and other relevant metrics aggregated for the last month. It delivers instant results in a single POST request without requiring separate retrieval tasks, supporting data breakdown across desktop, mobile, and tablet devices.

### Important Parameters

| Parameter | Type | Required/Optional | Constraints & Description |
| :--- | :--- | :--- | :--- |
| `keywords` | Array of strings | **Required** | Maximum of 1,000 keywords per request. Each keyword must not exceed 80 characters or 10 words. |
| `location_name` | String | **Required** (if no code/coordinate) | Full name of the target location (e.g., `"United States"`). |
| `location_code` | Integer | **Required** (if no name/coordinate) | Unique location ID (e.g., `2840`). |
| `location_coordinate` | String | **Required** (if no name/code) | Latitude and longitude coordinates (e.g., `"52.6178549,-155.352142"`). |
| `language_name` | String | **Required** (if no code) | Full name of the target language (e.g., `"English"`). |
| `language_code` | String | **Required** (if no name) | Unique language code (e.g., `"en"`). |
| `device` | String | Optional | Filter data by device. Allowed values: `desktop`, `mobile`, `tablet`, `all` (default). |
| `match` | String | Optional | Broadness of matches. Allowed values: `aggregate` (default), `broad`, `phrase`, `exact`. |

### Key Constraints & Limits
* **Rate Limits:** Up to 2,000 API calls per minute.
* **Payload Limits:** Maximum of 2,500 keywords can be passed in a single `keywords` array parameter.
* **Data Refresh:** Bing typically updates monthly historical keyword data after the 4th day of the current calendar month.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
