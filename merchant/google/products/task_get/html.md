---
type: Concept
title: Merchant - Google - Products - Task get - Html
description: Documentation for Merchant - Google - Products - Task get - Html
resource: https://docs.dataforseo.com/v3/merchant/google/products/task_get/html
tags: [merchant, google, products, task_get, html]
timestamp: 2026-07-05T19:09:06.509Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the raw HTML results of a previously submitted Google Shopping products task using its unique system identifier. The HTML payload is preserved in the response, allowing you to access the page exactly as it was scanned by the search engine crawler.

### Resource URL
`GET https://api.dataforseo.com/v3/merchant/google/products/task_get/html/$id`

### Key Parameters and Constraints

| Parameter | Location | Type | Resource Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | Path | String | Required; Must be in **UUID** format. | The unique task identifier generated upon creating the job. |

### Key Response Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `tasks.[].result.[].items.[].html` | String | The raw, scraped HTML content of the Google Shopping page. |
| `tasks.[].result.[].items.[].date` | String | The generation timestamp of the scanned HTML page formatted in UTC (`yyyy-mm-dd hh-mm-ss +00:00`). |

### Constraints & Rules
* **Storage Limit:** Results can only be retrieved free of charge for up to **7 days** after the task has been processed.
* **Billing Rule:** Charges are applied only when posting the initial task, not when fetching the HTML results.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
