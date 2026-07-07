---
type: Concept
title: Merchant - Amazon - Asin - Task get - Advanced
description: Documentation for Merchant - Amazon - Asin - Task get - Advanced
resource: https://docs.dataforseo.com/v3/merchant/amazon/asin/task_get/advanced
tags: [merchant, amazon, asin, task_get, advanced]
timestamp: 2026-07-05T19:01:55.805Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves detailed product specifications, modification listings, ratings, and customer reviews from Amazon using a previously created task identity. Results remain stored and accessible free of charge for up to 30 days after the initial task creation.

### Method and Endpoint URL
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/merchant/amazon/asin/task_get/advanced/$id`

### Key Request Parameters & Constraints

| Parameter | Type | Required / Optional | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | **Required** (Path Parameter) | Must be a valid unique UUID | The unique task identifier originally returned when posting the task. |

### Important Response Elements

*   **`tasks[].result[].asin`**: The targeted unique Amazon Standard Identification Number (ASIN).
*   **`items[].product_asins`**: Array listing ASINs of all identified product variations or modifications.
*   **`items[].top_local_reviews` / `top_global_reviews`**: Targeted arrays containing structured user review data, star ratings, and reviewer profile information.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
