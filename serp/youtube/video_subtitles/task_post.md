---
type: API Endpoint
title: Serp - Youtube - Video subtitles - Task post
description: Documentation for Serp - Youtube - Video subtitles - Task post
resource: https://docs.dataforseo.com/v3/serp/youtube/video_subtitles/task_post
tags: [serp, youtube, video_subtitles, task_post]
timestamp: 2026-07-05T17:46:25.817Z
---
<!-- AUTO:breadcrumbs -->
Up: [video subtitles overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### YouTube Subtitles API (Task Post)

This API allows you to retrieve subtitles, transcripts, and related metadata from a specified YouTube video. By submitting a Google Search location, language, and the target video ID, you can extract video transcripts along with their language, translated language, and timeline duration. 

---

### Important API Constraints

*   **Format & Method:** Requests must be sent as `JSON` (UTF-8) via `POST`.
*   **Rate Limits:** Maximum of 2,000 API calls per minute.
*   **Payload Limit:** Each POST call can contain no more than 100 tasks within the main payload array; exceeding this returns error `40006`.
*   **Postback Target:** If using `postback_url`, `postback_data` is required and must be set to `"advanced"`. 

---

### Key Parameters

#### Required Parameters
*   `video_id` (string): The unique YouTube video identifier (e.g., `"Y8Wu4rSNJms"`).
*   `location_code` (integer) OR `location_name` (string): The search location identifier (e.g., `2840` or `"United States"`).
*   `language_code` (string) OR `language_name` (string): The search language identifier (e.g., `"en"` or `"English"`).

#### Optional Parameters
*   `priority` (integer): Speed of execution. `1` = Normal (default), `2` = High priority (additional charges apply).
*   `subtitles_language` (string): Language code of the original text.
*   `subtitles_translate_language` (string): ISO language code target to translate the extracted subtitles.
*   `pingback_url` / `postback_url` (string): Webhook endpoints to receive notifications or compressed (gzip) results upon task completion. 
*   `postback_data` (string): Required if `postback_url` is specified. Allowed value: `"advanced"`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
