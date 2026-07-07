---
type: Concept
title: Business data - Google - Hotel searches - Task get
description: Documentation for Business data - Google - Hotel searches - Task get
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_searches/task_get
tags: [business_data, google, hotel_searches, task_get]
timestamp: 2026-07-05T19:23:06.122Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Hotel Searches API retrieves a detailed list of hotels, including prices, star ratings, images, and locations matching your initial task setup. Results are emulated with high accuracy based on the requested location, language, and search query parameters.

---

### Important Parameters

*   **`id`** *(path parameter, string, required)*: The unique task identifier in UUID format. Use this token to retrieve the results of a previously created task.

---

### Constraints

*   **Time Limit**: Task results are stored and accessible for a maximum of **30 days** after the task is created, after which they are deleted.
*   **Response Format**: Identifiers and dates are formatted strictly matching UUID and UTC (`yyyy-mm-dd hh-mm-ss +00:00`) standards, respectively.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
