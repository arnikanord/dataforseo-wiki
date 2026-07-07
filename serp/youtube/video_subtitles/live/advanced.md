---
type: Concept
title: Serp - Youtube - Video subtitles - Live - Advanced
description: Documentation for Serp - Youtube - Video subtitles - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/video_subtitles/live/advanced
tags: [serp, youtube, video_subtitles, live, advanced]
timestamp: 2026-07-05T17:47:15.917Z
---
<!-- AUTO:breadcrumbs -->
Up: [video subtitles overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### YouTube Video Subtitles API

The Live YouTube Subtitles Advanced API extracts real-time subtitle data, including transcript text, language, and precise timing, from a specified YouTube video. It allows developers to retrieve both original and translated closed captions directly from the video's watch page.

---

### Important Parameters

#### Main Parameters (Required)
*   `video_id` (string, **required**): The unique identifier of the target YouTube video (e.g., `Y8Wu4rSNJms`).
*   `location_code` (integer, **required** if `location_name` is empty): The numerical search engine location code (e.g., `2840`).
*   `language_code` (string, **required** if `language_name` is empty): The two-letter search engine language code (e.g., `en`).

#### Additional Parameters (Optional)
*   `location_name` (string): The full name of the geographical location (e.g., `United States`). Must be used if `location_code` is not specified.
*   `language_name` (string): The full name of the search language (e.g., `English`). Must be used if `language_code` is not specified.
*   `subtitles_language` (string): The language code of the original text resource.
*   `subtitles_translate_language` (string): The target language code if requesting translated subtitles (e.g., `es`, `fr`, `de`).

---

### Constraints
*   **Authentication**: Requires Basic Access Authentication using your DataForSEO credentials (API login and password).
*   **Request Format**: All data must be submitted in JSON format (UTF-8 encoded) via a `POST` request.
*   **Rate Limits**: A maximum of 2,000 API calls per minute is allowed.
*   **Task Limits**: Each Live SERP API call can contain only **one** task object inside the payload array.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
