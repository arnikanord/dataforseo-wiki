---
type: API Endpoint
title: App data - Google - App searches - Task post
description: Documentation for App data - Google - App searches - Task post
resource: https://docs.dataforseo.com/v3/app_data/google/app_searches/task_post
tags: [app_data, google, app_searches, task_post]
timestamp: 2026-07-05T19:10:40.713Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint allows you to schedule tasks to retrieve a list of ranked apps on Google Play for a specific keyword, localized by location and language. Results can be retrieved using a unique task ID, or delivered automatically via pingbacks or postbacks once processing is complete.

### Important Parameters

* **`keyword`** (string, Required): The search term to query (up to 700 characters). Special characters must be URL-encoded (e.g., `+` as `%2B`, `%` as `%25`).
* **`location_name`** or **`location_code`** (Required): The geographic location for the search. You must provide either the full name (e.g., `West Los Angeles,California,United States`) or the corresponding integer code (e.g., `9061121`).
* **`language_name`** or **`language_code`** (string, Optional): The language of the search results (e.g., `English` or `en`).
* **`depth`** (integer, Optional): The number of search results to return from the Google Play SERP. The default is `30` (maximum `200`), with billing calculated in increments of 30 results.
* **`postback_url`** (string, Optional): The server endpoint where DataForSEO will send the compressed JSON results in `gzip` format once completed.
* **`postback_data`** (string, Required if `postback_url` is specified): Specifies the format of the postback data, allowed values are `advanced` or `html`.

### Constraints

* **Rate Limits**: You can submit a maximum of 2,000 API calls per minute, and each POST call can contain a maximum of 100 tasks. Providing more than 100 tasks in a single request returns error `40006`.
* **Payload Format**: Content must be sent in JSON format with UTF-8 encoding.
* **Timeout**: When using callback URLs (`postback_url`/`pingback_url`), your receiving server must respond within 10 seconds to avoid connection termination and redirection to the 'Tasks Ready' list.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
