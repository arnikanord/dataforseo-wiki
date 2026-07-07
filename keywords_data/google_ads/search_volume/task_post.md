---
type: API Endpoint
title: Keywords data - Google ads - Search volume - Task post
description: Documentation for Keywords data - Google ads - Search volume - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/task_post
tags: [keywords_data, google_ads, search_volume, task_post]
timestamp: 2026-07-05T18:10:10.716Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to queue asynchronous tasks to retrieve Google Ads search volume, competition, and related keyword metrics for up to 1,000 keywords per payload. Since it is a standard task-based endpoint, data is processed asynchronously, and results can be retrieved via a subsequent `GET` request or delivered instantly using pingback/postback webhook URLs.

---

### Endpoints and HTTP Methods
*   **POST** `https://api.dataforseo.com/v3/keywords_data/google_ads/search_volume/task_post`

---

### Important Constraints
*   **Keyword Limitations:** Up to 1,000 keywords per task array. Each keyword must be $\le$ 80 characters, $\le$ 10 words, transformed to lowercase, and contain no prohibited UTF/emoji characters.
*   **Bulk Queue Limits:** Each request payload can contain a maximum of 100 tasks, with a rate limit of up to 2,000 API calls per minute.
*   **Historical Data:** Available for up to 4 years from the current date.
*   **Location Mutex:** You must specify only one of `location_name`, `location_code`, or `location_coordinate` (cannot combine them).
*   **Timeout & Postbacks:** Webhook servers responding to pingbacks/postbacks must reply within 10 seconds, otherwise the connection will be aborted.

---

### Key Parameters

| Field Name | Type | Requirement | Description |
| :--- | :--- | :--- | :--- |
| `keywords` | Array of Strings | **Required** | List of keywords to query. |
| `location_name` | String | Optional | Location name (e.g., `London,England,United Kingdom`). Overrides other location fields. |
| `location_code` | Integer | Optional | Unique search engine location code (e.g., `2840`). |
| `location_coordinate` | String | Optional | GPS coordinates formatted as `"latitude,longitude"`. |
| `date_from` | String | Optional | Starting date range (`"yyyy-mm-dd"`), back to a maximum of 4 years. |
| `date_to` | String | Optional | Ending date range (`"yyyy-mm-dd"`). Cannot include the current month. |
| `postback_url` | String | Optional | URL to send the compressed results payload once the task executes. |
| `pingback_url` | String | Optional | URL to notify your server via `GET` request when results are ready. |

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
