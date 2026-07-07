---
type: Concept
title: Serp - Baidu - Organic - Task get - Regular
description: Documentation for Serp - Baidu - Organic - Task get - Regular
resource: https://docs.dataforseo.com/v3/serp/baidu/organic/task_get/regular
tags: [serp, baidu, organic, task_get, regular]
timestamp: 2026-07-05T17:50:25.214Z
---
<!-- AUTO:breadcrumbs -->
Up: [baidu overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Baidu Organic SERP Results API

This API endpoint retrieves regular organic search engine results page (SERP) data from Baidu using a unique task identifier. The task results remain accessible for free download for up to 30 days after the initial task creation.

- **HTTP Method:** `GET`
- **Sandbox URL:** `https://sandbox.dataforseo.com/v3/serp/baidu/organic/task_get/regular/00000000-0000-0000-0000-000000000000`
- **Production URL:** `https://api.dataforseo.com/v3/serp/baidu/organic/task_get/regular/$id`

#### Important Parameters & Constraints

*   **`id`** (Path Parameter, String, Required): The unique task identifier formatted as a UUID. Results are stored and accessible via this ID for **30 days**.
*   **`get_website_url`** (Constraint): By default, Baidu URLs returned in the response are encrypted. Setting this parameter to `true` during task creation decrypts the URLs to direct links, but **multiplies the task cost by 10**.
*   **`spell` / Autocorrection** (Object): Contains alternative keyword results if Baidu auto-corrected the input search query (e.g., `did_you_mean`, `showing_results_for`).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
