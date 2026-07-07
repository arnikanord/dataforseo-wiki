---
type: Concept
title: Serp - Youtube - Video comments - Task get - Advanced
description: Documentation for Serp - Youtube - Video comments - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/video_comments/task_get/advanced
tags: [serp, youtube, video_comments, task_get, advanced]
timestamp: 2026-07-05T17:48:20.626Z
---
<!-- AUTO:breadcrumbs -->
Up: [video comments overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### YouTube Video Comments API

This GET endpoint retrieves advanced SERP results, including detailed metadata and user comments, for a specific YouTube video using a previously generated task identifier. Users are only billed for submitting the initial creation task, and resulting data can be accessed free of charge for up to 30 days.

#### Key Parameters

* **`id`** (string/UUID, Path Parameter): **Required**. The unique task identifier generated upon posting the initial comment retrieval request.

#### API Constraints and Rules

* **Result Availability**: Task results remain actively stored and retrievable in the system for exactly **30 days** post-creation.
* **Sandbox Support**: A testing environment containing dummy data is available at `https://sandbox.dataforseo.com/v3/serp/youtube/video_comments/task_get/advanced/00000000-0000-0000-0000-000000000000` which incurs no operational costs.
* **HTTP Authentication**: Requires Basic Access Authentication utilizing API credentials (`login` and `password`) encoded in Base64.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
