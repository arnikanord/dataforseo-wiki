---
type: Concept
title: Serp - Seznam - Organic - Task get - Advanced
description: Documentation for Serp - Seznam - Organic - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/seznam/organic/task_get/advanced
tags: [serp, seznam, organic, task_get, advanced]
timestamp: 2026-07-05T17:54:50.716Z
---
<!-- AUTO:breadcrumbs -->
Up: [seznam overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API documentation describes the schema and structured elements retrieved from Seznam Search Engine Results Pages (SERPs). It provides parsed output data for various Google-like SERP features such as organic listings, local packs, video, shopping, image blocks, and featured snippets.

### Important Parameters

*   **`type`** (string): The search engine type specified in the request POST array.
*   **`item_types`** (array): Supported SERP feature types found in the results. Values include `images`, `local_pack`, `organic`, `related_searches`, `top_stories`, `featured_snippet`, `video`, and `shopping`.
*   **`items`** (array): Contain the individual parsed search engine results. Important sub-properties per item include:
    *   **`rank_absolute`** (integer): Absolute position of the element among all items in the SERP.
    *   **`xpath`** (string): The precise XPath pointing to the element within the page structure.
    *   **`url`** (string): The destination URL of the search result.

### Constraints and Behaviours

*   **Character Decoding**: The plus symbol (`+`) within returned text fields is decoded to a space character.
*   **Spell Autocorrect Types**: The autocorrection `spell.type` field is restricted to `did_you_mean`, `showing_results_for`, `no_results_found_for`, or `including_results_for`.
*   **Always-Null Fields**: The `refinement_chips` property is always returned as `null`.
*   **`rectangle` Constraints**: Elements contain coordinate and pixel dimension parameters (e.g., `x`, `y`, `width`, `height`), but for Seznam, the `rectangle` parameter currently **always returns `null`** because the `calculate_rectangles` trigger is not yet supported for this search engine.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · html](html.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
