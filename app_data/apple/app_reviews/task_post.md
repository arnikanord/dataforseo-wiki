---
type: API Endpoint
title: App data - Apple - App reviews - Task post
description: Documentation for App data - Apple - App reviews - Task post
resource: https://docs.dataforseo.com/v3/app_data/apple/app_reviews/task_post
tags: [app_data, apple, app_reviews, task_post]
timestamp: 2026-07-05T19:17:36.121Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Apple App Reviews - Task Post API

This endpoint sets a task to retrieve reviews published on the App Store for a designated mobile application. Returned results are customized according to your specified language, location, and preferred sorting parameters.

#### Important Parameters

* **`app_id`** (string, **Required**): The unique numeric ID of the app on the App Store (e.g., `835599320`).
* **`location_name`** or **`location_code`** (string/integer, **Required**): The target geographical location configuration.
* **`language_name`** or **`language_code`** (string, **Required**): The target search engine language configuration (e.g., `en`).
* **`depth`** (integer, *Optional*): The number of reviews to return. Defaults to `25` with a maximum limit of `500`.
* **`sort_by`** (string, *Optional*): The review sorting criteria. Accepts `most_recent` or `most_helpful` (default).
* **`postback_url`** (string, *Optional*): The target endpoint for receiving gzip-compressed JSON results upon task completion. 
* **`postback_data`** (string, **Required if `postback_url` is used**): Must be set to `advanced`.

#### Constraints

* **Payload Limit**: A single POST request can contain a maximum of 100 tasks within the array. 
* **Rate Limits**: You can make up to 2,000 API calls per minute.
* **Billing System**: Billing is structured in increments of 25 reviews (e.g., setting a `depth` of 26 is charged as 50 reviews). 
* **Server Timeout**: For callback configurations (`pingback_url`/`postback_url`), your receiving server must respond within 10 seconds to avoid connection timeouts.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
