---
type: Concept
title: Serp - Google - Local finder - Live - Advanced
description: Documentation for Serp - Google - Local finder - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/local_finder/live/advanced
tags: [serp, google, local_finder, live, advanced]
timestamp: 2026-07-05T17:18:55.642Z
---
<!-- AUTO:breadcrumbs -->
Up: [local finder overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Google Local Finder SERP API

The Live Google Local Finder SERP API retrieves real-time local search engine results for a specified keyword and location. It supports advanced filtering like minimum star ratings or business open hours, delivering highly targeted local map pack results.

---

### Important Parameters

#### Request Parameters
*   `keyword` (string, **Required**): The target search term (up to 700 characters). Special characters like `%` and `+` must be URL-encoded as `%25` and `%2B` respectively.
*   `location_code` (integer, **Required** if `location_name` or `location_coordinate` is omitted): Unique numerical code representing the search location.
*   `location_name` (string, **Required** if `location_code` or `location_coordinate` is omitted): Textual name of the target location (e.g., `"London,England,United Kingdom"`).
*   `location_coordinate` (string, **Required** if `location_code` or `location_name` is omitted): GPS coordinates of the location formatted as `"latitude,longitude,zoom"` (e.g., `"52.6178549,-155.352142,20z"`).
*   `language_code` / `language_name` (string, **Required**): Language identifier of the search query (e.g., `"en"` or `"English"`).
*   `device` (string, Optional): Device type for the query. Takes values `desktop` (default) or `mobile`.
*   `depth` (integer, Optional): Number of results returned. Max value is `100`. Desktop defaults to `20`, and mobile defaults to `10`.
*   `min_rating` (integer, Optional): Filters results by review ratings. Accepted values: `3.5`, `4`, `4.5` (desktop) and `2` to `4.5` (mobile).
*   `time_filter` (string, Optional): Filters results based on operating hours (e.g., `"open_now"`, `"24_hours"`, or a specific day/hour combo like `"tuesday;18"`).

---

### Constraints

*   **Request Limit**: The API accepts up to 2000 total calls per minute, but each individual Live SERP API request must contain only **one task** in the payload array.
*   **Response Limits**: By default, desktop requests return up to 20 results and mobile requests return up to 10. Specifying a larger depth value is possible but may incur additional billing charges if the search engine returns more results.
*   **Data Formatting**: All payload data must be formatted in JSON with UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
