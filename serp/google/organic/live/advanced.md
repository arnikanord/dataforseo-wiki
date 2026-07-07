---
type: Concept
title: Serp - Google - Organic - Live - Advanced
description: Documentation for Serp - Google - Organic - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/organic/live/advanced
tags: [serp, google, organic, live, advanced]
timestamp: 2026-07-05T17:14:11.421Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API parses and returns structured data from Google search engine results pages (SERPs), including rich snippet features. It parses multiple organic and SERP layout elements such as ads, knowledge graphs, carousels, local packs, and AI overviews along with pixel coordinate geometry when enabled.

---

### Important Parameters

#### Request Parameters
*   `type` (string): The search engine type specified in the POST array.
*   `se_domain` (string): The search engine domain target (e.g., `google.com`).
*   `location_code` (integer): The unique location identifier code used to localize search results.
*   `language_code` (string): The targeted language code for the query.
*   `calculate_rectangles` (boolean, implied POST constraint): Set to `true` to populate coordinate data in the `rectangle` objects; otherwise, they return `null`.

#### Output Parameters
*   `item_types` (array): A list containing all search widget types discovered in the returned SERP (e.g., `organic`, `paid`, `ai_overview`, `map`).
*   `items` (array): Contains detailed, typed schema objects representing each search snippet and its metadata.
*   `rank_absolute` (integer): Position metrics indicating the absolute display order of an element on the parsed page.
*   `rectangle` (object): Cartographic pixel layouts containing coordinates (`x`, `y`) and dimensions (`width`, `height`) of parsed elements.

---

### Constraints
*   **Decoding Behavior**: Pluses (`+`) contained in queried strings are automatically decoded into space characters.
*   **Deprecation Warning**: The `faq` object is deprecated and permanently defaults to `null`.
*   **Coordinate Availability**: All `rectangle` metrics return `null` unless explicitly requested by toggling the POST parameter `calculate_rectangles` to `true`.
*   **Data Formatting**: Datetime properties must strictly follow the ISO 8601 subset or UTC formats (e.g., `yyyy-mm-dd hh-mm-ss +00:00`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [live · regular](regular.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task get · regular](../task_get/regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
