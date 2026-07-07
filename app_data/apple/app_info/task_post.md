---
type: API Endpoint
title: App data - Apple - App info - Task post
description: Documentation for App data - Apple - App info - Task post
resource: https://docs.dataforseo.com/v3/app_data/apple/app_info/task_post
tags: [app_data, apple, app_info, task_post]
timestamp: 2026-07-05T19:16:50.507Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint allows you to set up tasks for retrieving detailed information about specific App Store applications using their unique App Store IDs. You can configure locations, languages, and optional delivery methods like live callbacks (postbacks/pingbacks) to receive results once tasks are processed.

### Endpoint
*   **Method:** POST
*   **URL:** `https://api.dataforseo.com/v3/app_data/apple/app_info/task_post`

### Most Important Parameters

| Parameter | Type | Required / Optional | Description |
| :--- | :--- | :--- | :--- |
| `app_id` | string | **Required** | The numerical ID of the App Store application (e.g., `"835599320"`). |
| `location_name` | string | **Required\*** | Full name of the target search engine location (e.g., `"West Los Angeles,California,United States"`). \*Required if `location_code` is not provided. |
| `location_code` | integer | **Required\*** | Search engine location code (e.g., `2840`). \*Required if `location_name` is not provided. |
| `language_name` | string | **Required\*** | Full name of the target search engine language (e.g., `"English"`). \*Required if `language_code` is not provided. |
| `language_code` | string | **Required\*** | Search engine language code (e.g., `"en"`). \*Required if `language_name` is not provided. |
| `postback_url` | string | Optional | URL to send the gzip-compressed task results once completed. |
| `postback_data` | string | Optional\*\* | Data type sent to `postback_url`. Value must be `"advanced"`. \*\*Required if `postback_url` is specified. |
| `pingback_url` | string | Optional | URL to receive a simple GET notification when the task completes. |

### Constraints & Rate Limits
*   **Format:** JSON (UTF-8 encoding) payload containing an array of up to 100 tasks per POST request.
*   **Rate Limits:** Up to 2,000 API calls per minute.
*   **Error Limits:** Submitting over 100 tasks in a single request will return error `40006` for the excess tasks.
*   **Postback/Pingback Timeout:** External callback servers must respond within 10 seconds, or the connection will abort and the task will be moved to the manual "Tasks Ready" list.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
