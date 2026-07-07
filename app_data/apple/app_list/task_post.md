---
type: API Endpoint
title: App data - Apple - App list - Task post
description: Documentation for App data - Apple - App list - Task post
resource: https://docs.dataforseo.com/v3/app_data/apple/app_list/task_post
tags: [app_data, apple, app_list, task_post]
timestamp: 2026-07-05T19:16:13.214Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to set tasks to retrieve a ranked list of mobile applications from the top app charts on the Apple App Store. The results are targeted by specific app collections, categories, languages, and geographic locations.

---

### Important Parameters

#### Explicit Requirements (Request POST Body as JSON Array)

*   **`app_collection`** *(string, Required)*: The specific App Store chart to query. Accepted values: `top_free_ios`, `top_paid_ios`, `top_grossing_ios`, `new_ios`, `new_free_ios`, `new_paid_ios`.
*   **`location_name`** *(string, Required if `location_code` is not specified)*: The full name of the target location (e.g., `"West Los Angeles,California,United States"`).
*   **`location_code`** *(integer, Required if `location_name` is not specified)*: The unique location code identifier.
*   **`language_name`** *(string, Required if `language_code` is not specified)*: The full name of the target language (e.g., `"English"`).
*   **`language_code`** *(string, Required if `language_name` is not specified)*: The unique 2-letter language code (e.g., `"en"`).
*   **`postback_data`** *(string, Required if `postback_url` is specified)*: Must be set to `"advanced"`.

#### Optional Parameters
*   **`depth`** *(integer, Optional)*: The number of apps to return (up to `1000`; defaulted to `100`). It is recommended to use multiples of 100.
*   **`app_category`** *(string, Optional)*: Filters results by category (e.g., `"games"`, `"lifestyle"`).
*   **`priority`** *(integer, Optional)*: Execution tier (`1` = Normal [default], `2` = High). High priority incurs extra billing fees.
*   **`postback_url`** / **`pingback_url`** *(string, Optional)*: Callback URLs for automated result delivery or task completion alerts.

---

### Constraints

*   **Rate Limits**: Maximum of 2,000 API requests per minute. Each POST call must contain a maximum of 100 tasks; exceeding this limit yields a `40006` error.
*   **Billing/Unit Counting**: Billed per every 100 results returned (e.g., setting a `depth` of 101 results will incur charges for 2 units / 200 results).
*   **Response Timeout**: When using callbacks, client servers must respond to pingbacks/postbacks within 10 seconds, or the connection will timeout and the task will be sent to the "Tasks Ready" queue.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
