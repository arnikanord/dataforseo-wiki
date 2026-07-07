---
type: API Endpoint
title: Business data - Google - My business info - Task post
description: Documentation for Business data - Google - My business info - Task post
resource: https://docs.dataforseo.com/v3/business_data/google/my_business_info/task_post
tags: [business_data, google, my_business_info, task_post]
timestamp: 2026-07-05T19:20:30.925Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to create tasks to retrieve specific business information from Google My Business listing results. Users can target businesses using their name, distinct Google `cid`, or `place_id`, and customize the geographical and linguistic context of the search.

### Endpoint
`POST https://api.dataforseo.com/v3/business_data/google/my_business_info/task_post`

### Important Parameters

#### Request Body (JSON Array)
*   **`keyword`** (String, *Required*): The name of the local establishment (up to 700 characters), or identifier strings formatted as `cid:<value>` or `place_id:<value>`.
*   **`location_name`** (String, *Conditional*): Full name of the target search location (e.g., `London,England,United Kingdom`). Required if `location_code` or `location_coordinate` is not specified.
*   **`location_code`** (Integer, *Conditional*): Google location identifier code. Required if `location_name` or `location_coordinate` is not specified.
*   **`location_coordinate`** (String, *Conditional*): GPS coordinates specified as `latitude,longitude,radius`. Required if `location_name` or `location_code` is not specified.
*   **`language_name`** (String, *Conditional*): Full language name (e.g., `English`). Required if `language_code` is not specified.
*   **`language_code`** (String, *Conditional*): Two-letter language code (e.g., `en`). Required if `language_name` is not specified.
*   **`priority`** (Integer, *Optional*): Execution speed priority. Supports `1` (normal, default) or `2` (high priority, extra charge).
*   **`postback_url` / `pingback_url`** (String, *Optional*): Callback URLs for delivering results or completion notifications automatically.

---

### Constraints
*   **Rate Limits**: Maximum of 2,000 API calls per minute.
*   **Payload Size**: Each individual `POST` payload must contain no more than 100 tasks. Tasks exceeding this limit will return error code `40006`.
*   **Timeout Handling**: If utilizing callbacks and your server fails to respond within 10 seconds, the connection-timeout triggers and the completed task must be fetched via the "Tasks Ready" endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
