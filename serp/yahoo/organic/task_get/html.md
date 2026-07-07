---
type: Concept
title: Serp - Yahoo - Organic - Task get - Html
description: Documentation for Serp - Yahoo - Organic - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/task_get/html
tags: [serp, yahoo, organic, task_get, html]
timestamp: 2026-07-05T17:52:36.916Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This Yahoo Organic HTML API allows you to retrieve the raw HTML content of a previously processed Yahoo Search Engine Results Page (SERP). By requesting results using a specific task identifier, users can easily access and parse organic search data.

### Important Parameters & Constraints

*   **`id`** *(string, path parameter)*: **Required**. The unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format generated when the task was initially posted.
*   **Time Constraint**: Task results must be retrieved within **7 days** of posting the task, during which the retrieval is free of charge.
*   **Response Format**: Returns a JSON-encoded body containing a `tasks` array, with the key retrieved data stored inside `tasks[].result[].items[].html` as a raw HTML string.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · advanced](advanced.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
