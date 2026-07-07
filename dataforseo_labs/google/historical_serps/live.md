---
type: Concept
title: Dataforseo labs - Google - Historical serps - Live
description: Documentation for Dataforseo labs - Google - Historical serps - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/historical_serps/live
tags: [dataforseo_labs, google, historical_serps, live]
timestamp: 2026-07-05T18:35:03.113Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API documentation outlines the response body structure for retrieving historical Search Engine Results Pages (SERPs) and their parsed elements. It provides structured parameters describing overall SERP metadata and breaks down specific elements found on the page, such as organic listings, paid ads, knowledge graphs, and AI overviews.

### Important Parameters

* **`location_code`** (integer, POST payload): The database location code used to filter historical SERP data.
* **`language_code`** (string, POST payload): The language identifier corresponding to the target SERP data.
* **`items`** (array): Nested array containing structured data for all elements found on the SERP (e.g., `organic`, `paid`, `ai_overview`).
* **`type`** (string): Defines the type of SERP element parsed (e.g., `organic`, `carousel`, `answer_box`, `ai_overview`).
* **`rank_absolute`** (integer): The absolute 1-based vertical position of the element among all components on the SERP.
* **`rank_group`** (integer): Position within elements sharing the exact same `type` value.
* **`xpath`** (string): The precise XML Path Language expression highlighting the element's position in the HTML document.
* **`etv`** (float): Estimated Traffic Volume, calculated by multiplying Click-Through-Rate (CTR) by keyword search volume.

### Constraints & Formats

* **DateTime values:** All timestamp fields (e.g., `datetime`, `time_update`) follow the strict UTC format: `"yyyy-mm-dd hh:mm-ss +00:00"`.
* **String decoding:** Kept in URL-decoded format where `%##` is parsed and the plus sign (`+`) is translated into a space character.
* **Position limitations:** Alignment can only return values of `'left'` or `'right'`.
* **Coordinate calculations:** Pixel dimension objects (`rectangle`) containing `x`, `y`, `width`, and `height` coordinates default to `null` unless the POST parameter `calculate_rectangles` is set to `true`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
