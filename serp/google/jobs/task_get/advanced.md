---
type: Concept
title: Serp - Google - Jobs - Task get - Advanced
description: Documentation for Serp - Google - Jobs - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/jobs/task_get/advanced
tags: [serp, google, jobs, task_get, advanced]
timestamp: 2026-07-05T17:26:46.826Z
---
<!-- AUTO:breadcrumbs -->
Up: [jobs overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API retrieves detailed search engine results page (SERP) data for Google Jobs tasks submitted to DataForSEO. It returns job listing data—such as employer info, job titles, and locations—from tasks processed within the last 30 days.

### Important Parameters & Constraints

*   **`id`** (Required, String): A unique task identifier formatted as a [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) (e.g., `02261816-2027-0066-0000-c27d02864073`) passed in the GET URL path. 
*   **Response Availability Constraint**: Task results can only be requested and retrieved for up to **30 days** after the task is posted.
*   **Sandbox Testing**: Users can test integration constraints using a mockup endpoint by submitting the dummy UUID `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
