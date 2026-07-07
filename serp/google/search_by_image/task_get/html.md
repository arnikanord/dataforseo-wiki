---
type: Concept
title: Serp - Google - Search by image - Task get - Html
description: Documentation for Serp - Google - Search by image - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/search_by_image/task_get/html
tags: [serp, google, search_by_image, task_get, html]
timestamp: 2026-07-05T17:25:36.424Z
---
<!-- AUTO:breadcrumbs -->
Up: [search by image overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the raw HTML results of a previously submitted Google Search by Image task using its unique system identifier. The HTML result remains available and free to retrieve for up to 7 days after the task is posted.

---

### API Endpoint
- **HTTP Method:** `GET`
- **URL:** `https://api.dataforseo.com/v3/serp/google/search_by_image/task_get/html/$id`

---

### Important Parameters

| Parameter | Type | Position | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | Path | Yes | The unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format received when posting the initial task. |

---

### Constraints & Requirements
- **Authentication:** Requires Basic Authentication (using credentials retrieved from the DataForSEO dashboard).
- **Time Limit:** Tasks can only be retrieved within **7 days** of submission. 
- **Request Format:** The GET request should include a `Content-Type: application/json` header.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
