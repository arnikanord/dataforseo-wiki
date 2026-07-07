---
type: Concept
title: Merchant - Google - Sellers - Task get - Advanced
description: Documentation for Merchant - Google - Sellers - Task get - Advanced
resource: https://docs.dataforseo.com/v3/merchant/google/sellers/task_get/advanced
tags: [merchant, google, sellers, task_get, advanced]
timestamp: 2026-07-05T19:06:56.111Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves details and advanced sellers' results from Google Shopping by using a unique task identifier. It provides structured data about merchant offers, prices, and seller rankings extracted directly from Google Shopping SERP.

### Important Parameters & Constraints

*   **`id` (string, Required)**: The unique task identifier in UUID format. It must be requested within 30 days after posting the task, during which results can be retrieved for free.
*   **Response Elements**:
    *   **`items` (array)**: Contains parsed SERP results categorized as either `shops_list` or `buy_on_google` elements.
    *   **Price Fields**: `base_price`, `tax`, `shipping_price`, and `total_price` are calculated as absolute monetary units rather than percentage rates.
*   **Sandbox Testing**: Free testing with dummy response structures is available via the dedicated sandbox path using the ID `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
