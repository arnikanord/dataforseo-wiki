---
type: Concept
title: Serp - Youtube - Video subtitles - Overview
description: Documentation for Serp - Youtube - Video subtitles - Overview
resource: https://docs.dataforseo.com/v3/serp/youtube/video_subtitles/overview
tags: [serp, youtube, video_subtitles, overview]
timestamp: 2026-07-05T17:46:17.122Z
---
<!-- AUTO:breadcrumbs -->
Up: [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The YouTube Video Subtitles API retrieves detailed subtitle data from a specified YouTube video, including the subtitled text, language, and duration. It supports both the Live method for real-time data delivery and the Standard method (Normal/High priority) for asynchronous processing via POST/GET tasks.

### Important Parameters
* **`video_id`** (Required): The unique identifier of the target YouTube video.
* **`os`** (Optional): Specifies the operating system for desktop-only results (Acceptable values: `Windows`, `macOS`).
* **`postback_url`** / **`pingback_url`** (Optional): Endpoints to receive automated notifications or result payloads upon task completion.

### Constraints
* **Platform Limitation**: Results are restricted to `desktop` search engine result pages (SERPs) only.
* **Rate Limits**: A maximum of 2,000 combined POST and GET API calls per minute is allowed.
* **Task Batching**: Each POST call must contain no more than 100 individual tasks.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
