---
type: API Endpoint
title: Keywords data - Bing - Keyword performance - Task post
description: Documentation for Keywords data - Bing - Keyword performance - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_performance/task_post
tags: [keywords_data, bing, keyword_performance, task_post]
timestamp: 2026-07-05T18:19:55.119Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API allows you to schedule tasks to retrieve historical Bing keyword performance metrics, such as ad positions, clicks, and impressions, aggregated from the previous calendar month. It supports targeting by specific match types, geographic locations, languages, and device types (mobile, desktop, and tablet).

---

### Important Parameters

#### Request Parameters (POST)
*   **`keywords`** *(array of strings, Required)*: An array of up to 1,000 keywords to analyze. Each keyword must be $\le$ 80 characters and $\le$ 10 words.
*   **`location_name`** / **`location_code`** / **`location_coordinate`** *(Required - Choose one)*: Validates the target geographic location. Coordinates must be provided in `"latitude,longitude"` format.
*   **`language_name`** / **`language_code`** *(Required - Choose one)*: Specifies the language of the target search.
*   **`device`** *(string, Optional)*: Filters metrics by device. Allowed values: `desktop`, `mobile`, `tablet`, `all` (default).
*   **`match`** *(string, Optional)*: Keyword match type. Allowed values: `aggregate` (default), `broad`, `phrase`, `exact`.
*   **`postback_url`** / **`pingback_url`** *(string, Optional)*: Endpoint URLs to receive a gzip-compressed POST payload or a GET notification once the task is complete.

#### Response Parameters
*   **`tasks.id`** *(string)*: Unique UUID of the created task used to retrieve results later.
*   **`tasks.cost`** *(float)*: Amount in USD charged for the specific task.

---

### Constraints and Limits
*   **Max Rate Limits**: Up to 2,000 API calls per minute; each POST call can contain a maximum of 100 task objects.
*   **Keyword Limit**: A maximum of 1,000 keywords per task array.
*   **System Timeout**: Postback/pingback server endpoints must respond within 10 seconds, or the connection will timeout and the results will be saved to the database for manual retrieval.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
