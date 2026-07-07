---
type: Concept
title: Serp - Google - Autocomplete - Task get - Advanced
description: Documentation for Serp - Google - Autocomplete - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/autocomplete/task_get/advanced
tags: [serp, google, autocomplete, task_get, advanced]
timestamp: 2026-07-05T17:28:05.916Z
---
<!-- AUTO:breadcrumbs -->
Up: [autocomplete overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Autocomplete Advanced Results API

This GET endpoint retrieves advanced autocomplete search query suggestions and Google SERP features (like refinement chips) for a previously created task. It allows you to collect detailed search bar predictions using the unique task identifier generated during task creation.

---

### Http Request
`GET https://api.dataforseo.com/v3/serp/google/autocomplete/task_get/advanced/$id`

---

### Important Parameters & Constraints

*   **`id`** *(path parameter, string, required)*: The unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format.
*   **Time Limit**: Results are available to retrieve for up to **30 days** after the task is posted.
*   **Pricing**: You are only charged for posting the task; retrieving the results using this endpoint is free.
*   **Sandbox**: A free, pre-configured sandbox endpoint is available for testing with dummy data using ID `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
