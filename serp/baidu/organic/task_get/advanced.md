---
type: Concept
title: Serp - Baidu - Organic - Task get - Advanced
description: Documentation for Serp - Baidu - Organic - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/baidu/organic/task_get/advanced
tags: [serp, baidu, organic, task_get, advanced]
timestamp: 2026-07-05T17:50:05.853Z
---
<!-- AUTO:breadcrumbs -->
Up: [baidu overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API documentation details the response schema for retrieving advanced Baidu Organic search engine results (SERP). It breaks down global search metadata alongside granular parameters for diverse SERP features, including organic listings, paid ads, maps, local packs, shopping items, and structured schemas like reviews and pricing.

### Important Parameters & Constraints

*   **`type` (string):** The search engine type specified in the initial POST request.
*   **`se_domain` (string):** The specific search engine domain queried.
*   **`location_code` (integer) & `language_code` (string):** The location and language identifiers used to run the search.
*   **`item_types` (array):** Lists the kinds of SERP features present in the response (e.g., `organic`, `paid`, `local_pack`, `related_searches`, `shopping`).
*   **`items` (array):** Structured payload of parsed search results. Every search result item contains the following critical positioning coordinates:
    *   **`rank_group` (integer):** Relative position of the element among items of the same type.
    *   **`rank_absolute` (integer):** Absolute visual position on the SERP page.
    *   **`page` (integer):** The specific paginated search results page (e.g., 1, 2).
*   **`rectangle` (object):** Visual dimension coordinates (`x`, `y`, `width`, `height`). **Constraint:** This object is currently not supported for Baidu and will always return `null`.
*   **`about_this_result` (object):** Meta-information about the search snippet. **Constraint:** This object is not supported for Baidu and will always return `null`.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · html](html.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
