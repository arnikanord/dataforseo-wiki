---
type: Concept
title: Merchant - Amazon - Asin - Task get - Html
description: Documentation for Merchant - Amazon - Asin - Task get - Html
resource: https://docs.dataforseo.com/v3/merchant/amazon/asin/task_get/html
tags: [merchant, amazon, asin, task_get, html]
timestamp: 2026-07-05T19:02:05.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API retrieves the raw HTML page results of an Amazon ASIN task by using its unique task identifier. The data is available to be requested for free within 7 days of posting the task.

### Endpoint
`GET https://api.dataforseo.com/v3/merchant/amazon/asin/task_get/html/$id`

### Key Parameters
* **`id`** *(path parameter, string, required)*: The unique task identifier in UUID format received when posting the task.

### Constraints & Important Notes
* The HTML results of a completed task are stored and available for download for **maximum 7 days** from the creation date.
* Authentication requires a Basic Auth header containing your DataForSEO API credentials in `Base64` encoding.
* The API returns a standard `20000` status code upon a successful request.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
