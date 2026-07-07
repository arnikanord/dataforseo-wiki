---
type: API Endpoint
title: Merchant - Amazon - Products - Tasks ready
description: Documentation for Merchant - Amazon - Products - Tasks ready
resource: https://docs.dataforseo.com/v3/merchant/amazon/products/tasks_ready
tags: [merchant, amazon, products, tasks_ready]
timestamp: 2026-07-05T19:04:30.611Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The **'Tasks Ready'** endpoint retrieves a list of completed, uncollected Amazon product tasks when using the standard method without a postback URL. This list returns unique task IDs which can then be fetched and processed via the 'Task GET' endpoint.

---

### Important Parameters

| Parameter | Type | Position | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `$se` | `string` | URL Path | No | The search engine name (e.g., `amazon`) to filter tasks. |
| `Authorization` | `string` | Header | Yes | Basic Authentication header (`Basic <base64_credentials>`). |
| `Content-Type` | `string` | Header | Yes | Must be set to `application/json`. |

---

### Constraints & Limitations

*   **Rate Limits:** Users are limited to a maximum of **20 API calls per minute**.
*   **Result Limits:** Each API call returns up to **1000 tasks** completed within the previous **3 days**.
*   **Data Retention:** Tasks are automatically removed from the queue once collected or after **3 days (72 hours)** if left uncollected.
*   **Postback Conflict:** Tasks configured with a `postback_url` will not appear in this list unless your server failed to acknowledge the postback (returned an HTTP status code outside of the `200–300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
