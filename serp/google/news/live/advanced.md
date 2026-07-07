---
type: Concept
title: Serp - Google - News - Live - Advanced
description: Documentation for Serp - Google - News - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/news/live/advanced
tags: [serp, google, news, live, advanced]
timestamp: 2026-07-05T17:20:41.030Z
---
<!-- AUTO:breadcrumbs -->
Up: [news overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Google News SERP API

The Live Google News SERP API delivers real-time search engine results page (SERP) data from Google News based on your target keyword, location, and language. It provides structured output for search elements like "Top Stories" and "News Search" with optional advanced features, such as pixel ranking measurements.

#### Important Parameters & Constraints

*   **`keyword`** (string, **Required**): The search query (up to 700 characters). Queries containing unsupported operators (e.g., `cache:`) will fail, and advanced operators (like `site:` or `intitle:`) multiply the task cost by 5.
*   **`location_code`** (integer) / **`location_name`** (string) / **`location_coordinate`** (string) (**Required**): Specifies the geographical target. You must provide exactly one of these targeting fields.
*   **`language_code`** (string) / **`language_name`** (string) (**Required**): Specifies the search language. You must provide exactly one of these fields.
*   **`depth`** (integer, Optional): Limits how many results to return. Defaults to `10` with a maximum limit of `200`.
*   **`calculate_rectangles`** (boolean, Optional): If set to `true`, the API calculates the pixel layout and dimensions of the SERP elements, which doubles the base task cost.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
