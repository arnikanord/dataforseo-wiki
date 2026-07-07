---
type: Concept
title: Serp - Bing - Organic - Task get - Regular
description: Documentation for Serp - Bing - Organic - Task get - Regular
resource: https://docs.dataforseo.com/v3/serp/bing/organic/task_get/regular
tags: [serp, bing, organic, task_get, regular]
timestamp: 2026-07-05T17:41:55.829Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves regular search engine results page (SERP) data for Bing organic search tasks. You submit a GET request using a unique task identifier to access organic listings, paid ads, and related search queries.

### API Endpoint
```http
GET https://api.dataforseo.com/v3/serp/bing/organic/task_get/regular/$id
```

### Important Parameters

| Parameter | Location | Type | Description |
| :--- | :--- | :--- | :--- |
| **`id`** | Path | String | **Required.** The unique task identifier in UUID format. |

### Constraints & Rules
* **Task Lifespan:** Retrieve task results within **30 days** of task creation, after which the data is deleted.
* **Billing:** Charges are only applied when posting a task; retrieving completed task results is free. 
* **Sandbox Support:** Test execution and view mock structures without charges by using the sandbox URL path with a dummy UUID: `00000000-0000-0000-0000-000000000000`.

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
