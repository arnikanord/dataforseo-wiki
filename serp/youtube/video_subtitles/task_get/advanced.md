---
type: Concept
title: Serp - Youtube - Video subtitles - Task get - Advanced
description: Documentation for Serp - Youtube - Video subtitles - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/video_subtitles/task_get/advanced
tags: [serp, youtube, video_subtitles, task_get, advanced]
timestamp: 2026-07-05T17:47:00.617Z
---
<!-- AUTO:breadcrumbs -->
Up: [video subtitles overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### YouTube Subtitles Advanced Results API

This GET endpoint retrieves detailed subtitles and closed captions from a specific YouTube video using a pre-existing task identifier. It provides the structured timestamped text sentences alongside parameters indicating the video title, subtitle count, languages, and absolute search engine results page (SERP) positions.

#### Important Parameters & Constraints

*   **`id` (path, string):** *Required.* The unique task identifier in UUID format. This token is valid for retrieving results at no additional cost for up to **30 days** after the task is posted.
*   **`items` (response, array):** Contains the actual subtitle datasets containing:
    *   `text` (string): The transcribed/translated subtitle segment.
    *   `start_time` / `end_time` (integer): Start and end markers for the text in seconds.
    *   `duration_time` (integer): Length of the subtitle segment in seconds.
*   **Sandbox Testing:** Developers can test integrations without consuming credits by querying the free Sandbox URL using the dummy ID `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
