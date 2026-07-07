---
type: Concept
title: Serp - Bing - Organic - Live - Advanced
description: Documentation for Serp - Bing - Organic - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/bing/organic/live/advanced
tags: [serp, bing, organic, live, advanced]
timestamp: 2026-07-05T17:42:15.228Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API documentation details the response schema for retrieving live, advanced Bing organic search engine results (SERP). It breaks down diverse search result types—including organic results, paid ads, localized packs, hotel mappings, and AI-generated overviews (Copilot)—along with positional and dimension tracking coordinates.

### Key Parameters

* **`type`** (string): The search engine type specified in the POST request.
* **`se_domain`** (string): The search engine domain used for the query.
* **`location_code`** (integer): The geographic location code associated with the search.
* **`language_code`** (string): The language code used for the query.
* **`items`** (array): An array of elements containing the actual search results returned in the SERP.
* **`calculate_rectangles`** (boolean, request parameter): When set to `true` in the request, populates the `rectangle` coordinates object for visual layout mapping; otherwise, it returns `null`.

### Constraints & Important Handlers

* **String Decoding**: The plus character (`+`) in queries is automatically decoded to a space character.
* **Date-Time Format**: All timestamps (e.g., `datetime`, `timestamp`) are returned strictly in the UTC format: `yyyy-mm-dd hh-mm-ss +00:00`.
* **Zero Values and Nulls**: 
  * Features such as `about_this_result` and `related_result` are not supported by the Bing search engine and will always return `null`.
  * The `rectangle` positional parameters (`x`, `y`, `width`, `height`) require explicit activation in the POST request to be populated.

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
