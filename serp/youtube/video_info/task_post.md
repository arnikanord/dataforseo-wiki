---
type: API Endpoint
title: Serp - Youtube - Video info - Task post
description: Documentation for Serp - Youtube - Video info - Task post
resource: https://docs.dataforseo.com/v3/serp/youtube/video_info/task_post
tags: [serp, youtube, video_info, task_post]
timestamp: 2026-07-05T17:44:00.736Z
---
<!-- AUTO:breadcrumbs -->
Up: [video info overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The YouTube Video Info API allows you to retrieve comprehensive key metrics and metadata for specific video watching pages, including publisher channel details. It operates asynchronously by creating parsing tasks via POST requests, with results available once processing finishes.

### Important Constraints
- **Payload Limits**: Max 2,000 API calls per minute; each POST call can contain a maximum of 100 tasks (excess tasks trigger a `40006` error).
- **Callback Timeout**: If using `pingback_url` or `postback_url`, your server must respond within 10 seconds, or the connection will time out and the task will transition to the ‘Tasks Ready’ list.
- **Payload Obligation**: All POST requests must be encoded in JSON (UTF-8).

### Important Parameters

| Parameter | Type | Required/Optional | Description |
| :--- | :--- | :--- | :--- |
| `video_id` | string | **Required** | The unique identifier of the target YouTube video (e.g., `vQXvyV0zIP4`). |
| `location_code` | integer | **Required** (if no `location_name`) | Search engine location code (e.g., `2840`). Cannot be used with `location_name`. |
| `location_name` | string | **Required** (if no `location_code`) | Full name of the search engine location (e.g., `United States`). |
| `language_code` | string | **Required** (if no `language_name`) | Search engine language code (e.g., `en`). Cannot be used with `language_name`. |
| `language_name` | string | **Required** (if no `language_code`) | Full name of the search engine language (e.g., `English`). |
| `priority` | integer | Optional | Task execution speed: `1` for normal priority (default), `2` for high priority (additional charges apply). |
| `postback_url` | string | Optional | Endpoint URL for receiving task results compressed in `gzip` format. |
| `postback_data` | string | **Required** (if `postback_url` is used) | Must be set to `advanced`. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
