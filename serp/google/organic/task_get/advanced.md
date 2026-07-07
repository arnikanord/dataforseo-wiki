---
type: Concept
title: Serp - Google - Organic - Task get - Advanced
description: Documentation for Serp - Google - Organic - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/organic/task_get/advanced
tags: [serp, google, organic, task_get, advanced]
timestamp: 2026-07-05T17:13:00.127Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This API returns advanced structured data from Google Search Engine Results Pages (SERPs), detailing various parsed components such as organic results, ads, maps, knowledge graphs, and AI overviews. It extracts precise indexing metrics, localized configurations, and exact visual coordinate layouts (rectangles) for each featured element present on the retrieved SERP page.

---

### Important Parameters

* **`type`** (string): The search engine type specified in the POST array (e.g., `'organic'`).
* **`se_domain`** (string): The targeted active search engine domain used to query results.
* **`location_code`** (integer): The unique location identifier matching the geographical location of the search request.
* **`language_code`** (string): The language code configuration applied to the query.
* **`items`** (array): Containing all extracted page components (such as `'organic'`, `'paid'`, `'knowledge_graph'`, `'ai_overview'`).
* **`calculate_rectangles`** (boolean, POST option dependency): When enabled, populates the exact pixel coordinate dimensions (`x`, `y`, `width`, `height`) of the element's layout container in the response `rectangle` object.

---

### Key Constraints

* **String Spaces Decoding**: Plus symbols (`+`) inside request string inputs are automatically decoded into standard space characters.
* **Coordinate Nullability**: The positional `rectangle` parameter defaults to `null` unless the POST request parameter `calculate_rectangles` is explicitly configured to `true`.
* **Depreciation**: The `faq` object within organic items is deprecated and constantly returns native `null` values.
* **Asynchronous Flags**: Content for complex AI-driven components like `ai_overview` may require setting `load_async_ai_overview` to `true` on the initial POST request to return structural elements instead of cache snapshots.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · html](html.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
