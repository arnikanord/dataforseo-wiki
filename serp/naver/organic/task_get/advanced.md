---
type: Concept
title: Serp - Naver - Organic - Task get - Advanced
description: Documentation for Serp - Naver - Organic - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/naver/organic/task_get/advanced
tags: [serp, naver, organic, task_get, advanced]
timestamp: 2026-07-05T17:56:16.444Z
---
<!-- AUTO:breadcrumbs -->
Up: [naver overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API documentation outlines the structure of search engine results pages (SERPs) retrieved specifically for Naver. It details the schema for various returned elements, including organic results, paid ads, images, videos, maps, local packs, and related searches.

### Most Important Parameters and Constraints

*   **`items` (Array):** The core response payload containing individual SERP elements, structured around specific component schemas (`organic`, `paid`, `local_pack`, `related_searches`, `map`, `video`, `images`).
*   **`rank_absolute` (Integer):** Indicates the absolute position (1-based index) of an item among all elements on the SERP pages.
*   **`rank_group` (Integer):** Indicates the position of an item relative only to other returned elements of the exact same `type`.
*   **`spell` (Object):** Contains Naver's automatic keyword corrections, indicating a type (such as `did_you_mean` or `showing_results_for`) and the corrected `keyword`.
*   **`rectangle` (Object [Constraint]):** Always returns `null` because the physical pixel-coordinate metric `calculate_rectangles` is currently unsupported for Naver search tasks.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · html](html.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
