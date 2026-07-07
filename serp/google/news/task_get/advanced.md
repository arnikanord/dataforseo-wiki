---
type: Concept
title: Serp - Google - News - Task get - Advanced
description: Documentation for Serp - Google - News - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/news/task_get/advanced
tags: [serp, google, news, task_get, advanced]
timestamp: 2026-07-05T17:20:05.721Z
---
<!-- AUTO:breadcrumbs -->
Up: [news overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google News SERP Advanced Results API

Retrieves detailed Search Engine Result Page (SERP) data for Google News based on a pre-assigned task identifier. This endpoint yields comprehensive search result components, including organic news searches, top stories, refinement options, and element placement coordinates.

---

### Important Parameters

*   **`id`** (Path Parameter, String, Required): The unique identifier of the posted task in UUID format (e.g., `02261816-2027-0066-0000-c27d02864073`).

---

### Constraints & Rules

*   **Format restriction**: The `id` must be a valid, system-generated UUID.
*   **Time limit**: Task results can only be requested and retrieved within **30 days** of posting the initial task.
*   **Authentication**: Requests require Basic HTTP Authentication using your DataForSEO credentials.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
