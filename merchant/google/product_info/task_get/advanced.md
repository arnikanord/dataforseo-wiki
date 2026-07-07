---
type: Concept
title: Merchant - Google - Product info - Task get - Advanced
description: Documentation for Merchant - Google - Product info - Task get - Advanced
resource: https://docs.dataforseo.com/v3/merchant/google/product_info/task_get/advanced
tags: [merchant, google, product_info, task_get, advanced]
timestamp: 2026-07-05T19:07:36.445Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Shopping Product Info API retrieves the advanced specifications, variations, and seller details for a specific Google Shopping product. Utilizing a task ID generated from a previously posted request, users can fetch detailed structured results within a 30-day window.

### API Endpoint
`GET https://api.dataforseo.com/v3/merchant/google/product_info/task_get/advanced/$id`

### Key Parameters & Constraints

*   **`id`** (string, Required): The unique task identifier in UUID format (e.g., `04171306-0696-0188-0000-98b668ecaf09`) used to request the results.
*   **Time Limit**: Task results are in-system and available for free retrieval for **30 days** after the task is posted.
*   **Sandbox Mode**: A cost-free testing endpoint is available using the dummy ID `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
