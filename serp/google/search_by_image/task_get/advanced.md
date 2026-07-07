---
type: Concept
title: Serp - Google - Search by image - Task get - Advanced
description: Documentation for Serp - Google - Search by image - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/search_by_image/task_get/advanced
tags: [serp, google, search_by_image, task_get, advanced]
timestamp: 2026-07-05T17:25:16.429Z
---
<!-- AUTO:breadcrumbs -->
Up: [search by image overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API retrieve advanced search-by-image result data from Google, matching input images to relevant keywords, refinement chips, spell corrections, and search engine result pages (SERPs). It supports structured details for extracted SERP components, including organic listings, related image searches, and exact pixel coordinates of page elements.

### Key Parameters & Constraints

* **`tasks`** (array, required)
  * Unique array containing processing tasks.
  * **`id`** (string): Must be a valid unique task identifier in **UUID** format.
  * **`status_code`** (integer): Task-specific execution status, ranging strictly between `10000` and `60000`.

* **`result`** (array)
  * Contains the image metadata and matching SERP elements.
  * **`datetime`** (string): Timestamp of the retrieval, constrained to UTC format: `"yyyy-mm-dd hh-mm-ss +00:00"`.
  * **`item_types`** (array): Lists returned result categories. Restricted to: `organic`, `images`.

* **`items`** (array)
  * Specific elements returned from the SERP.
  * **`type`** (string): Identifies the element classification. Must be either `organic` or `images`.
  * **`position`** (string): Alignment of the element in SERP. Allowed values: `left`, `right`.
  * **`rectangle`** (object, optional): Cartesian coordinates (`x`, `y`, `width`, `height` in pixels) of the snippet; returns `null` unless `calculate_rectangles` is set to `true` in the POST request.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
