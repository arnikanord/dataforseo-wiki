---
type: API Endpoint
title: Merchant - Google - Products - Tasks ready
description: Documentation for Merchant - Google - Products - Tasks ready
resource: https://docs.dataforseo.com/v3/merchant/google/products/tasks_ready
tags: [merchant, google, products, tasks_ready]
timestamp: 2026-07-05T19:08:40.519Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of IDs for completed Google Shopping Products tasks that have not yet been collected or sent via postback. It serves as a polling mechanism to identify ready task results, which can then be fetched using the corresponding task collection endpoints.

---

### Key Headers & Authentication
* **Authorization**: `Basic <credentials>` (Base64-encoded `login:password`)
* **Content-Type**: `application/json`

---

### Endpoint URLs
* **Google Products Specific**: `GET https://api.dataforseo.com/v3/merchant/google/products/tasks_ready`
* **Custom Search Engine**: `GET https://api.dataforseo.com/v3/merchant/$se/tasks_ready`
* **General Merchant API**: `GET https://api.dataforseo.com/v3/merchant/tasks_ready`

---

### Constraints & Limitations
* **Rate Limits**: Up to **20 API calls per minute**.
* **Task Retention**: Completed tasks remain in the list for a maximum of **3 days** (72 hours) or until they are collected.
* **Volume Limits**: Each API call returns up to **1,000 completed tasks**.
* **Postback Exclusion**: Tasks configured with a `postback_url` will not appear on this list unless the postback attempt failed (returned an HTTP status code outside the `200-300` range).

---

### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| **`tasks_count`** | integer | The number of tasks returned in the payload. |
| **`tasks`** | array | Array containing the metadata for each ready task. |
| **`tasks.id`** | string | The unique task identifier formatted as a UUID. |
| **`tasks.result`** | array | Array containing the detailed status and URLs for result retrieval. |
| **`tasks.result.endpoint_advanced`** | string | The target URL path to collect detailed JSON results for the task. |
| **`tasks.result.endpoint_html`** | string | The target URL path to collect raw HTML results for the task. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
