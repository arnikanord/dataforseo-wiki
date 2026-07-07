---
type: Concept
title: Keywords data - Clickstream data - Dataforseo search volume - Live
description: Documentation for Keywords data - Clickstream data - Dataforseo search volume - Live
resource: https://docs.dataforseo.com/v3/keywords_data/clickstream_data/dataforseo_search_volume/live
tags: [keywords_data, clickstream_data, dataforseo_search_volume, live]
timestamp: 2026-07-05T18:27:20.615Z
---
<!-- AUTO:breadcrumbs -->
Up: [clickstream data overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves real-time normalized search volume data based on either Clickstream or Bing search volume data for up to 1,000 keywords in a single post request. It allows users to target specific geographical locations and languages to fetch current and historical monthly search volume statistics.

### HTTP Endpoint
`POST https://api.dataforseo.com/v3/keywords_data/clickstream_data/dataforseo_search_volume/live`

### Rate Limits & Constraints
*   **Request Limit:** No more than 12 requests per minute per account.
*   **API Payload Limitation:** Maximum of 1,000 keywords in a single `keywords` array per request.
*   **Global Rate Limit:** Up to 2,000 API calls per minute.

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `keywords` | Array of Strings | **Yes** | The list of target keywords to retrieve search volume for. Maximum of 1000 keywords. |
| `location_name` | String | **Conditional** | Full name of search engine location (e.g., `United States`). Required if `location_code` is not set. |
| `location_code` | Integer | **Conditional** | Integer code of the search engine location (e.g., `2840`). Required if `location_name` is not set. |
| `language_name` | String | **Conditional** | Full name of the search engine language (e.g., `English`). Required if `language_code` is not set. |
| `language_code` | String | **Conditional** | String code of the search engine language (e.g., `en`). Required if `language_name` is not set. |
| `use_clickstream` | Boolean | Optional | Default is `true`. When set to `false`, Bing search volume is used (where available). |
| `tag` | String | Optional | User-defined task identifier (maximum of 255 characters). |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
