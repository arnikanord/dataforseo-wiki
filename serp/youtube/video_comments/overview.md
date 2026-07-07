---
type: Concept
title: Serp - Youtube - Video comments - Overview
description: Documentation for Serp - Youtube - Video comments - Overview
resource: https://docs.dataforseo.com/v3/serp/youtube/video_comments/overview
tags: [serp, youtube, video_comments, overview]
timestamp: 2026-07-05T17:47:22.343Z
---
<!-- AUTO:breadcrumbs -->
Up: [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The YouTube Video Comments API retrieves the top 20 comments for a specified YouTube video, along with author details and key comment metrics. It supports both real-time data retrieval via the Live method and a more cost-effective queue-based processing via the Standard (POST/GET) method.

### Important Parameters
* **`video_id`** *(Required)*: The unique identifier of the YouTube video for which you want to retrieve comments.
* **`OS`** *(Optional)*: Specifies the operating system for the desktop-only SERP results; supported values are `Windows` and `macOS`.
* **`depth`** *(Optional)*: The number of comment results to retrieve; setting this above the default of 20 increases the task cost incrementally (billed in increments of 20).
* **`postback_url`** / **`pingback_url`** *(Optional)*: Endpoints used in the Standard method to receive automated notifications or result payloads upon task completion.

### Constraints
* **Platform Limitation**: Results are restricted to `desktop` search engine results pages only.
* **Rate Limits**: Users are limited to a maximum of 2,000 combined POST and GET API calls per minute, with each POST call containing a maximum of 100 tasks.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
