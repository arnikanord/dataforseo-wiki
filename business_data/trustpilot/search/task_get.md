---
type: Concept
title: Business data - Trustpilot - Search - Task get
description: Documentation for Business data - Trustpilot - Search - Task get
resource: https://docs.dataforseo.com/v3/business_data/trustpilot/search/task_get
tags: [business_data, trustpilot, search, task_get]
timestamp: 2026-07-05T19:28:44.321Z
---
<!-- AUTO:breadcrumbs -->
Up: [trustpilot overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Trustpilot Search Results Endpoint

This endpoint retrieves a list of relevant business profiles on Trustpilot based on a previously initiated search task. It emulates exact search parameters to deliver accurate, non-personalized organic search results.

### Important Parameters

*   **`id`** (Path Parameter, Required): A unique task identifier in UUID format (e.g., `04011058-0696-0199-0000-2196151a15cb`) used to fetch the results.

### Constraints

*   **Expiration**: The task results are only stored and accessible for **30 days** after the task has been created.
*   **Request Type**: Only responds to GET requests at the specific task URL: `https://api.dataforseo.com/v3/business_data/trustpilot/search/task_get/$id`.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
