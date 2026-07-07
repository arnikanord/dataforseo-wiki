---
type: API Endpoint
title: App data - Google - App reviews - Task post
description: Documentation for App data - Google - App reviews - Task post
resource: https://docs.dataforseo.com/v3/app_data/google/app_reviews/task_post
tags: [app_data, google, app_reviews, task_post]
timestamp: 2026-07-05T19:13:37.425Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to set tasks to retrieve user reviews for specific mobile applications published on Google Play. Results are tailored to your designated location and language configurations, and can be delivered asynchronously via pingback or postback URLs.

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `app_id` | string | **Yes** | The unique ID of the mobile application on Google Play (e.g., `org.telegram.messenger`). |
| `location_name` | string | **Conditional** | Full name of the target location. Required if `location_code` is not specified. |
| `location_code` | integer | **Conditional** | Unique search engine location code. Required if `location_name` is not specified. |
| `language_name` | string | **Conditional** | Full name of the target language. Required if `language_code` is not specified. |
| `language_code` | string | **Conditional** | Unique search engine language code. Required if `language_name` is not specified. |
| `depth` | integer | No | Number of reviews to return. Defaults to `150` (Max: `100,000`). Billed in increments of 150 reviews. |
| `postback_data` | string | **Conditional** | Datatype sent to your server (`advanced` or `html`). Required if `postback_url` is defined. |

### Constraints & Rate Limits
* **HTTP Method**: `POST` only, with payloads encoded in JSON (UTF-8).
* **Rate Limits**: Maximum of 2,000 API calls per minute. 
* **Payload Size**: High-volume batches are capped at 100 tasks per single POST request; exceeding this limit yields error code `40006`.
* **Webhook Timeout**: Postback/Pingback target servers must respond within 10 seconds to avoid connection timeouts.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
