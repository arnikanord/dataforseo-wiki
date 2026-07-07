---
type: API Endpoint
title: App data - Google - App info - Task post
description: Documentation for App data - Google - App info - Task post
resource: https://docs.dataforseo.com/v3/app_data/google/app_info/task_post
tags: [app_data, google, app_info, task_post]
timestamp: 2026-07-05T19:12:40.815Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint schedules a payload task to retrieve detailed information for a specified Google Play Store application based on geographical location and language. All requests are charged per task and must be submitted as a JSON-encoded array.

### Important Parameters

*   **`app_id`** (string) — **Required**. The unique identifier of the target mobile application on Google Play (e.g., `org.telegram.messenger`).
*   **`location_name`** or **`location_code`** (string/integer) — **Required** (one of the two must be provided). The target search engine location name or numerical location code.
*   **`language_name`** or **`language_code`** (string) — **Required** (one of the two must be provided). The target search engine language name or language code.
*   **`priority`** (integer) — *Optional*. Task execution priority: `1` for normal execution (default) or `2` for high execution priority (additional charges apply).
*   **`postback_url`** (string) — *Optional*. The webhook URL where compressed task results are pushed upon completion.
*   **`postback_data`** (string) — **Required if `postback_url` is set**. The payload data type format (`advanced` or `html`).

### Constraints

*   **Data Format**: Requests must use the HTTP POST method and be encoded in JSON (UTF-8).
*   **Rate Limits**: A maximum of 2,000 API calls per minute is allowed.
*   **Batch Limits**: Each POST request must contain a maximum of 100 individual task objects; exceeding this limit yields a `40006` error for surplus tasks. 
*   **Postback/Pingback Timeout**: The client destination server must respond to notifications within 10 seconds, or the connection will timeout and the task will shift to the 'Tasks Ready' queue.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
