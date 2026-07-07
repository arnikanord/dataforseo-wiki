---
type: Concept
title: Serp - Youtube - Video info - Overview
description: Documentation for Serp - Youtube - Video info - Overview
resource: https://docs.dataforseo.com/v3/serp/youtube/video_info/overview
tags: [serp, youtube, video_info, overview]
timestamp: 2026-07-05T17:43:41.417Z
---
<!-- AUTO:breadcrumbs -->
Up: [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The YouTube Video Info API retrieves detailed data about a specified YouTube video, including key content metrics and channel information, directly from the video's watching page. It supports both real-time data delivery via the Live method and a more cost-effective, asynchronous workflow via the Standard (POST/GET) method.

### Important Parameters
* **`video_id`** (Required): The unique identifier of the specific YouTube video to retrieve data for.
* **`device` / `os`** (Constraint-Specific): Configures the operating system for the desktop-only results (supports `Windows` or `macOS`).
* **`postback_url` / `pingback_url`** (Optional): Endpoints used in the Standard method to receive notifications or automated payload delivery upon task completion.

### Constraints
* **Platform Limitation:** Results are strictly limited to `desktop` SERP simulation only.
* **Rate Limits:** A maximum of 2,000 combined POST and GET API calls are allowed per minute.
* **Batch Limits:** Each POST request can contain a maximum of 100 individual tasks.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
