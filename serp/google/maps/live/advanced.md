---
type: Concept
title: Serp - Google - Maps - Live - Advanced
description: Documentation for Serp - Google - Maps - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/maps/live/advanced
tags: [serp, google, maps, live, advanced]
timestamp: 2026-07-05T17:17:21.025Z
---
<!-- AUTO:breadcrumbs -->
Up: [maps overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Live Google Maps SERP API

The Live Google Maps SERP API retrieves real-time local business listing data, rankings, and reviews from the top 100 Google Maps search results based on a specified keyword and location. It delivers granular structured details on both organic businesses and paid local ads in a single, fast JSON response.

## Most Important Parameters

### Required Parameters
*   `keyword` (string): The search query (up to 700 characters). Special characters must be URL-encoded (e.g., `+` as `%2B`, `%` as `%25`).
*   `location_code` (integer) OR `location_name` (string) OR `location_coordinate` (string): Defines the target search area. You must specify exactly one of these identifiers. GPS coordinates must follow the `"latitude,longitude,zoom"` format.
*   `language_code` (string) OR `language_name` (string): Defines the language of the search results (e.g., `en` or `English`).

### Optional Parameters & Constraints
*   `depth` (integer): Number of search results to parse. Defaults to `100`; maximum allowed is `700`.
*   `device` (string): Target device type. Can be `desktop` (default) or `mobile`. *Note: Mobile requests are limited to 20 results per SERP.*
*   `os` (string): Operating system. Supports `windows` or `macos` for desktop, and `android` or `ios` for mobile.
*   `search_this_area` (boolean): Controls whether results are strictly limited to the specified coordinates viewport (`true`) or allow Google Maps to fetch matching listings outside it (`false`). Defaults to `true`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
