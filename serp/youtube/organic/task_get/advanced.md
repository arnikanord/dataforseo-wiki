---
type: Concept
title: Serp - Youtube - Organic - Task get - Advanced
description: Documentation for Serp - Youtube - Organic - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/organic/task_get/advanced
tags: [serp, youtube, organic, task_get, advanced]
timestamp: 2026-07-05T17:45:35.233Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves details and organic search results for a specific YouTube SERP task using its unique system identifier. It provides deep, structured parsed insights on channels, videos, advertisement placements, and playlists generated from the search.

---

### Method and Endpoint
- **HTTP Method:** `GET`
- **Sandbox URL:** `https://sandbox.dataforseo.com/v3/serp/youtube/organic/task_get/advanced/00000000-0000-0000-0000-000000000000`
- **Production URL:** `https://api.dataforseo.com/v3/serp/youtube/organic/task_get/advanced/$id`

---

### Important Parameters

#### Path Parameters
* **`id`** *(string, Required)*: The unique task identifier in UUID format returned during the initial POST request. Results are accessible free of charge for up to **30 days** after posting a task.

---

### Key Constraints and Rules
- **Task Lifespan:** Saved tasks expire and are permanently deleted after **30 days**.
- **Execution Cost:** Making a `GET` request to retrieve results does not incur extra charges; you are charged only when posting the initial task.
- **Authentication:** Requires Basic Authentication using credentials retrieved from the DataForSEO dashboard.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
