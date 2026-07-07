---
type: Concept
title: Merchant - Amazon - Products - Task get - Html
description: Documentation for Merchant - Amazon - Products - Task get - Html
resource: https://docs.dataforseo.com/v3/merchant/amazon/products/task_get/html
tags: [merchant, amazon, products, task_get, html]
timestamp: 2026-07-05T19:04:56.210Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves the raw HTML page results of an Amazon product search task using its unique system identifier. Users can fetch these stored results for free up to 7 days after the task has been submitted and processed.

### Endpoint
`GET https://api.dataforseo.com/v3/merchant/amazon/products/task_get/html/$id`

### Key Parameters
* **`id`** *(Path Parameter, string)*: **Required.** The unique task identifier in UUID format returned when the task was initially created.

### Key Constraints
* **Availability Window:** Task results are only available for extraction within **7 days** of being generated.
* **Authentication:** Requires Basic Authentication using your DataForSEO developer credentials (API login and password).
* **Format:** The response body containing the raw `html` page is returned within a structured JSON object (`tasks.result.items.html`).

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
