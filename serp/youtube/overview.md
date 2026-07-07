---
type: Concept
title: Serp - Youtube - Overview
description: Documentation for Serp - Youtube - Overview
resource: https://docs.dataforseo.com/v3/serp/youtube/overview
tags: [serp, youtube, overview]
timestamp: 2026-07-05T17:43:01.204Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The YouTube SERP API delivers structured search engine results and metadata from YouTube based on specific keywords, video IDs, locations, languages, and device operating systems. It supports both real-time retrieval via the Live method and asynchronous queueing through the cost-effective Standard method (with optional postback/pingback URLs).

### Important Parameters
* **`keyword` / `video_id`** *(String)*: The search term or the specific YouTube video identifier to retrieve data for.
* **`location` / `language`** *(String)*: Geographic and language parameters used to emulate localized search results.
* **`device` / `os`** *(String)*: Desktop (Windows, macOS) or Mobile (available for YouTube Organic only).
* **`depth`** *(Integer)*: The number of results to retrieve (default is 20).
* **`postback_url` / `pingback_url`** *(String)*: User-specified endpoints for receiving automated notifications or payload deliveries upon task completion.

### Constraints
* **Rate Limits**: A maximum of 2,000 combined POST and GET API calls per minute, with each POST payload capped at 100 tasks.
* **Device Limits**: All endpoints are restricted to `desktop` (Windows, macOS) except for *YouTube Organic*, which also supports `mobile`.
* **Pricing Multipliers**: Specifying a `depth` value above the default of 20 scales cost proportionally (billed per block of 20 results), while *YouTube Video Info* and *YouTube Subtitles* queries incur a flat 3x premium charge over standard SERP rates.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [organic](organic/overview.md)
- [video comments](video_comments/overview.md)
- [video info](video_info/overview.md)
- [video subtitles](video_subtitles/overview.md)
<!-- /AUTO:child-links -->
