---
type: Concept
title: Business data - Google - Hotel info - Task get - Advanced
description: Documentation for Business data - Google - Hotel info - Task get - Advanced
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_info/task_get/advanced
tags: [business_data, google, hotel_info, task_get, advanced]
timestamp: 2026-07-05T19:24:32.021Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [business data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API retrieve structured data for a specific hotel entity on the Google Hotels platform using a previously set task ID. It returns granular lodging details including amenities, descriptions, user reviews, location scores, and real-time pricing from both official and third-party booking sources.

### Important Parameters

*   **`id`** (Path Parameter / String)  
    The unique task identifier formatted as a UUID. Results must be retrieved using this ID within 30 days of the task creation.

### Constraints

*   **Temporary Storage Period:** Retrieved results are available to access for free only within 30 days of the task setting.
*   **Result Persistence:** Your account is charged only for setting the task; subsequent GET requests for the same `id` are free within the 30-day window.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
