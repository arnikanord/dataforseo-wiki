---
type: API Endpoint
title: App data - Apple - App searches - Task post
description: Documentation for App data - Apple - App searches - Task post
resource: https://docs.dataforseo.com/v3/app_data/apple/app_searches/task_post
tags: [app_data, apple, app_searches, task_post]
timestamp: 2026-07-05T19:15:30.526Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to set tasks to retrieve a list of apps ranking on the Apple App Store for specific keywords. Results can be customized using location and language parameters, and retrieved later using the task ID or programmatically via pingbacks and postbacks.

### Important Parameters

#### Required
* **`keyword`** (string): The search term to target (up to 700 characters). Special characters like `+` and `%` must be URL-encoded (e.g., `%2B` and `%25`).
* **`location_name`** or **`location_code`** (string/integer): The target location name (e.g., `West Los Angeles,California,United States`) or its corresponding location code (e.g., `9061121`).
* **`language_name`** or **`language_code`** (string): The target language name (e.g., `English`) or language code (e.g., `en`).
* **`postback_data`** (string): Required only if `postback_url` is used. Must be set to `advanced`.

#### Optional
* **`depth`** (integer): The number of results to return from the SERP. Defaults to `100` (maximum value is `700`). Specifying values in multiples of 100 is highly recommended.
* **`priority`** (integer): Task execution priority. `1` for normal (default) and `2` for high priority (additional charges apply).
* **`postback_url`** (string): The URL where gzip-compressed task results are sent upon completion.
* **`pingback_url`** (string): The URL notified via a GET request once the task is completed.
* **`tag`** (string): A user-defined identifier (up to 255 characters) returned in the response payload.

### Constraints
* **Rate Limits:** Maximum of 2,000 API calls per minute, with a maximum of 100 tasks per individual POST request. Exceeding 100 tasks returns error code `40006`.
* **Timeout Limits:** Postback/pingback destinations must respond within 10 seconds, or the connection will abort and tasks will be moved to the "Tasks Ready" queue.
* **Billing Unit:** Accounts are billed in increments of 100 results returned (e.g., a depth of `101` incurs the cost of 200 results).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
