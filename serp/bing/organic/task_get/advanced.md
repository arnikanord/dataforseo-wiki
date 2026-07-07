---
type: Concept
title: Serp - Bing - Organic - Task get - Advanced
description: Documentation for Serp - Bing - Organic - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/bing/organic/task_get/advanced
tags: [serp, bing, organic, task_get, advanced]
timestamp: 2026-07-05T17:41:44.923Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint delivers structured data from Bing search engine results pages (SERPs), returning comprehensive details about organic, paid, and rich snippet elements. It enables search engine optimization (SEO) analysis by tracking page ranks, absolute values, domain details, layout coordinates, and modern features like AI overviews.

### Important Parameters

* **`type`** (string, Required in POST): Specifies the search engine type.
* **`se_domain`** (string, Required in POST): The target search engine domain (e.g., `bing.com`).
* **`location_code`** (integer, Required in POST): The geographical location code used for localized search results.
* **`language_code`** (string, Required in POST): The language setting for the search request.
* **`items`** (array): Contains analyzed SERP elements, dynamically filtered by recognized types (e.g., `organic`, `paid`, `answer_box`, `local_pack`, `ai_overview`).
* **`calculate_rectangles`** (boolean, Optional in POST): Controls if pixel coordinate dimensions (`rectangle` object with `x`, `y`, `width`, `height`) are calculated and returned.

### Constraints

* **String Decoding**: The plus symbol (`+`) in query inputs will automatically decode into a space character.
* **Date Formats**: All timestamp fields (e.g., `datetime`, `timestamp`) strictly use the UTC format: `yyyy-mm-dd hh-mm-ss +00:00`.
* **Platform Limitations**: The `about_this_result` and `related_result` objects are not supported by the Bing platform and will always return `null`.
* **Visual Coordinates Nullability**: The `rectangle` object (present in all output elements) will resolve to `null` unless `calculate_rectangles` is specifically enabled in the initial POST request.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · html](html.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
