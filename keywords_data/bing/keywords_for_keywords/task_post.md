---
type: API Endpoint
title: Keywords data - Bing - Keywords for keywords - Task post
description: Documentation for Keywords data - Bing - Keywords for keywords - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keywords_for_keywords/task_post
tags: [keywords_data, bing, keywords_for_keywords, task_post]
timestamp: 2026-07-05T18:18:55.711Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint schedules a task to retrieve up to 3,000 keyword suggestions from Bing Ads based on up to 200 specified seed terms. It is an asynchronous (Standard) method where results can be accessed later via GET requests, pingbacks, or postbacks.

### Endpoint
`POST https://api.dataforseo.com/v3/keywords_data/bing/keywords_for_keywords/task_post`

### Important Constraints
*   **Rate Limits:** Maximum of 2,000 API calls per minute, with no more than 100 tasks per single POST request.
*   **Keyword Limits:** Maximum of 200 seed keywords per task; each keyword is limited to a maximum of 100 characters.
*   **Historical Data:** Available for a maximum of 24 months.

### Key Parameters

#### Required Parameters
*   `keywords` (array): The seed terms for mapping. Maximum 200 lowercase strings.
*   **Location** (One of the following is required):
    *   `location_name` (string): Full location name (e.g., `"London,England,United Kingdom"`).
    *   `location_code` (integer): Google/Bing location ID (e.g., `2840`).
    *   `location_coordinate` (string): Latitude and longitude (e.g., `"52.6178549,-155.352142"`).
*   **Language** (One of the following is required):
    *   `language_name` (string): Supported options include `English`, `French`, or `German`.
    *   `language_code` (string): Supported codes include `en`, `fr`, or `de`.

#### Optional Parameters
*   `keywords_negative` (array): Up to 200 keywords to exclude from results.
*   `sort_by` (string): Sort parameter (`search_volume`, `cpc`, `competition`, or `relevance`). Default is `relevance`.
*   `device` (string): Target device filter (`all`, `mobile`, `desktop`, `tablet`). Default is `all`.
*   `date_from` / `date_to` (string): Custom historical range formatted as `"yyyy-mm-dd"`.
*   `postback_url` / `pingback_url` (string): Callback URLs for automated result delivery.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
