---
type: Concept
title: Serp - Google - Local finder - Live - Html
description: Documentation for Serp - Google - Local finder - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/local_finder/live/html
tags: [serp, google, local_finder, live, html]
timestamp: 2026-07-05T17:19:10.535Z
---
<!-- AUTO:breadcrumbs -->
Up: [local finder overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API provides raw HTML pages of Google Local Finder search engine results based on a specified keyword, location, and language. It allows users to retrieve live local business search listings directly from Google using custom geolocation coordinates, device types, and advanced filters like business hours or minimum ratings.

### Important Parameters

#### Main Parameters
*   `keyword` (string, **Required**): The search term (up to 700 characters). Special characters must be properly encoded (e.g., `+` as `%2B` and `%` as `%25`).
*   `location_code` (integer, **Required** if `location_name` or `location_coordinate` is not specified): Unique search engine location identifier.
*   `language_code` (string, **Required** if `language_name` is not specified): Unique search engine language identifier code (e.g., `en`).
*   `device` (string, Optional): The device type used to fetch results. Can be `desktop` (default) or `mobile`.
*   `depth` (integer, Optional): Number of results to parse. Default is `20` for desktop and `10` for mobile; maximum allowed is `100` for both.

#### Additional Filter Parameters
*   `location_coordinate` (string, Optional): GPS coordinates format `"latitude,longitude,zoom"`. Maximum of 7 decimal digits for lat/long. Zoom values range from `4z` to `18z`.
*   `min_rating` (string, Optional): Filters results by minimum rating. Desktop options: `3.5`, `4`, `4.5`. Mobile options: `2`, `2.5`, `3`, `3.5`, `4`, `4.5`.
*   `time_filter` (string, Optional): Filters results by availability (e.g., `"open_now"`, `"24_hours"`, or days/times like `"tuesday;18"`).

### Constraints
*   **Request Limit**: Up to 2,000 API calls per minute.
*   **Batch Size**: Each Live SERP API call can contain only one task in the payload array.
*   **Billing details**: Accounts are billed per SERP containing up to 20 results for desktop or up to 10 results for mobile. Specifying higher `depth` limits may incur extra charges.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
