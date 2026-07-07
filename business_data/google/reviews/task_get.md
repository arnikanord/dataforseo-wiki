---
type: Concept
title: Business data - Google - Reviews - Task get
description: Documentation for Business data - Google - Reviews - Task get
resource: https://docs.dataforseo.com/v3/business_data/google/reviews/task_get
tags: [business_data, google, reviews, task_get]
timestamp: 2026-07-05T19:26:05.713Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Reviews Results API

This endpoint retrieves localized Google Reviews data for a specific business establishment using a unique task identifier. The returned payload includes detailed reviewer profiles, ratings, text, image attachments, owner responses, and review highlights.

#### Endpoint
**GET** `https://api.dataforseo.com/v3/business_data/google/reviews/task_get/$id`

#### Key Parameters & Constraints

*   **`id`** *(Path Parameter, string, Required)*: A unique task identifier in UUID format returned during task creation.
*   **Time Limit**: Task results are stored and can be retrieved for free within **30 days** of task creation.
*   **Sandbox Mode**: Free testing is available using the sandbox ID `00000000-0000-0000-0000-000000000000` via `https://sandbox.dataforseo.com/v3/business_data/google/reviews/task_get/00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
