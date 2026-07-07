---
type: Concept
title: Serp - Youtube - Video info - Task get - Advanced
description: Documentation for Serp - Youtube - Video info - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/video_info/task_get/advanced
tags: [serp, youtube, video_info, task_get, advanced]
timestamp: 2026-07-05T17:44:26.224Z
---
<!-- AUTO:breadcrumbs -->
Up: [video info overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### YouTube Video Info Results API

This API endpoint retrieves detailed information and search engine results page (SERP) elements for a specific YouTube video using a unique task identifier. It returns comprehensive details about the video, channel metadata, subscriber data, subtitle configurations, and available streaming qualities.

---

### Key Parameter

*   **`id`** *(string, Required)*: A unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format. It can be used free of charge for up to 30 days after the task is posted to retrieve results.

---

### Constraints & Important Rules

*   **Task Validity**: Results are stored and accessible only within a **30-day window** following the initial POST request.
*   **Sandbox Mode**: Free testing is available via the sandbox endpoint using the mock UUID `00000000-0000-0000-0000-000000000000`.
*   **Response Handling**: The API returns custom task status codes ranging from `10000` to `60000`. Integrating a robust exception-handling system to manage these codes is highly recommended.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
