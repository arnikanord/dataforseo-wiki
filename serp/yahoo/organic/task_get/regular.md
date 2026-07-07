---
type: Concept
title: Serp - Yahoo - Organic - Task get - Regular
description: Documentation for Serp - Yahoo - Organic - Task get - Regular
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/task_get/regular
tags: [serp, yahoo, organic, task_get, regular]
timestamp: 2026-07-05T17:52:25.935Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the organic search engine results page (SERP) data from Yahoo for a previously created task using its unique identifier. While the task setup incurs a charge, retrieving the parsed results within 30 days is free of charge.

### Important Parameters

*   **`id`** (path parameter, string, required): The unique task identifier in UUID format generated upon task submission.

### Constraints and Rules

*   **Task Validity Window:** Results must be requested within **30 days** of task creation.
*   **Endpoint Limitation:** This specific "regular" endpoint only returns data for `organic`, `paid`, and `featured_snippet` result types (use the "Advanced" endpoint for full SERP features).
*   **Sandbox Testing:** Free testing with dummy data is available using the sandbox path: `/v3/serp/yahoo/organic/task_get/regular/00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · advanced](advanced.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
