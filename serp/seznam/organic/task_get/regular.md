---
type: Concept
title: Serp - Seznam - Organic - Task get - Regular
description: Documentation for Serp - Seznam - Organic - Task get - Regular
resource: https://docs.dataforseo.com/v3/serp/seznam/organic/task_get/regular
tags: [serp, seznam, organic, task_get, regular]
timestamp: 2026-07-05T17:55:06.929Z
---
<!-- AUTO:breadcrumbs -->
Up: [seznam overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves parsed, regular organic search engine results page (SERP) data from Seznam using a unique task identifier. Results are available for retrieval free of charge for up to 30 days after the initial task is posted.

---

### Important Key Parameters

| Parameter | Locality | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | Path | string | **Yes** | The unique task identifier in UUID format used to retrieve the task results. |

---

### Key Constraints

*   **Endpoint-Specific Scope:** This endpoint only returns data for items of the `'organic'` type. To retrieve other SERP features such as images, local packs, or videos, the [Seznam Organic Advanced SERP](https://docs.dataforseo.com/v3/serp/seznam/organic/task_get/advanced) endpoint must be used.
*   **Data Retention:** Tasks can be queried and retrieved only within a **30-day window** after the task has been created.
*   **Sandbox Mode:** A free testing endpoint is accessible using a dummy ID `00000000-0000-0000-0000-000000000000` via the sandbox base URL `https://sandbox.dataforseo.com`.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
