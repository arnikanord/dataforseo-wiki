---
type: Concept
title: Serp - Yahoo - Organic - Live - Advanced
description: Documentation for Serp - Yahoo - Organic - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/live/advanced
tags: [serp, yahoo, organic, live, advanced]
timestamp: 2026-07-05T17:53:15.223Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation details the structured response returned by the Yahoo Organic Advanced SERP API, which parses search engine results pages (SERPs) into structured JSON. It maps diverse SERP elements—including organic results, paid ads, shopping, local packs, and featured snippets—alongside metadata like absolute absolute ranks, positions, and nested elements.

### Important Parameters

* **`type` (string):** The search engine type specified in the POST request.
* **`se_domain` (string):** The specific search engine domain queried (e.g., Yahoo domain).
* **`location_code` (integer):** The geographic location code used to fetch localized results.
* **`language_code` (string):** The language code used for the search query execution.
* **`item_types` (array of strings):** Array containing the types of components found on the SERP (e.g., `organic`, `paid`, `images`, `local_pack`).
* **`items` (array of objects):** Main payload array containing the distinct parsed search result elements.

### Key Constraints and Limitations

* **URL Decoding Constraint:** Plus characters (`+`) within search terms or parameters are automatically decoded into actual space characters.
* **Yahoo Feature Limitations:** The features `about_this_result` and `related_result` are completely unsupported by the Yahoo search engine and will strictly return `null`.
* **Coordinates Mapping Limitation:** The `rectangle` object (containing Cartesian coordinates `x`, `y`, `width`, and `height`) always equates to `null` because the `calculate_rectangles` parameter is currently unsupported for the Yahoo engine.

<!-- AUTO:sibling-links -->
## Related methods

- [live · html](html.md)
- [live · regular](regular.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task get · regular](../task_get/regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
