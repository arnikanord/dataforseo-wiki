---
type: API Endpoint
title: Keywords data - Bing - Search volume history - Task post
description: Documentation for Keywords data - Bing - Search volume history - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume_history/task_post
tags: [keywords_data, bing, search_volume_history, task_post]
timestamp: 2026-07-05T18:17:00.614Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to programmatically set standard queue tasks to retrieve historical Bing search volume data for up to 1,000 keywords per request. It supports monthly, weekly, or daily granularities for up to two previous years and accepts location-specific and language-specific targeting parameters.

### Important Parameters

#### Required Parameters (Conditional)
* **`keywords`** (array of strings, Required): A list of up to 1,000 search terms (maximum of 100 characters per keyword).
* **Location** (One of the following is required):
  * **`location_name`** (string): Full name of the search engine location (e.g., `"United States"`).
  * **`location_code`** (integer): Unique location identifier (e.g., `2840`).
  * **`location_coordinate`** (string): Latitude and longitude formatted as `"latitude,longitude"`.
* **Language** (One of the following is required):
  * **`language_name`** (string): Full name of the target language (e.g., `"English"`).
  * **`language_code`** (string): Language identifier code (e.g., `"en"`).

#### Optional Parameters
* **`period`** (string): Aggregation timeframe; can be `monthly` (last 24 months), `weekly` (last 15 weeks), or `daily` (last 45 days). Default is `monthly`.
* **`device`** (array of strings): Limits data to specific device types. Values: `mobile`, `desktop`, `tablet`, `non_smartphones`.
* **`date_from` / `date_to`** (string): Custom time range payload in `"yyyy-mm-dd"` format (maximum historical span is 2 years back).
* **`postback_url` / `pingback_url`** (string): Callback URLs for delivering results or completion notifications.

---

### Constraints
* **Rate Limits:** Maximum of 2,000 API calls per minute, with a maximum of 100 separate task objects bundled inside a single POST payload.
* **Character limit:** Individual keywords are capped at 100 characters; user-defined `tag` values are limited to 255 characters.
* **Callback Timeout:** Your postback/pingback server must respond within 10 seconds, or the connection will timeout and the results will be routed to the standard ready queue.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
