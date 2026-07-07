---
type: Concept
title: Serp - Bing - Organic - Live - Regular
description: Documentation for Serp - Bing - Organic - Live - Regular
resource: https://docs.dataforseo.com/v3/serp/bing/organic/live/regular
tags: [serp, bing, organic, live, regular]
timestamp: 2026-07-05T17:42:35.917Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API allows users to request real-time organic search engine results pages (SERPs) from Bing for specified keywords, locations, and languages. It delivers detailed structured JSON data including organic results, paid ads, and related searches.

### Key Parameters

#### Required Parameters
*   `keyword` (string): The search query (maximum of 700 characters). Special characters must be URL-encoded (e.g., `%` as `%25` and `+` as `%2B`).
*   `location_code` (integer) OR `location_name` (string) OR `location_coordinate` (string): The geographic target for the search query. Coordinates must be formatted as `"latitude,longitude"` with up to 7 decimal digits.
*   `language_code` (string) OR `language_name` (string): The target language code (e.g., `en`) or full name (e.g., `English`).

#### Optional Parameters
*   `depth` (integer): Parsing depth representing the number of results to return. Defaults to `10` with a maximum value of `200`.
*   `device` (string): The device type to emulate. Accepts `desktop` (default) or `mobile`.
*   `os` (string): The device operating system. Supported values are `windows` (default) or `macos` for desktop, and `android` (default) or `ios` for mobile.
*   `target` (string): Narrow down results to a specific domain, subdomain, or exact URL using wildcards (`*`).
*   `stop_crawl_on_match` (array): A list of up to 10 target objects containing a `match_type` and `match_value` to halt the crawl once matched.

### Constraints & Rules
*   **Location/Language Mutual Exclusivity**: You must provide either a location code, location name, or coordinates, but shouldn't specify more than one. Similarly, you must provide either `language_code` or `language_name`, but not both.
*   **Character Limits**: The `keyword` field is restricted to 700 characters, and the optional `tag` field is capped at 255 characters.
*   **Result Limits**: The maximum crawl pages limit (`max_crawl_pages`) is `100` (default is `1`), which complements the absolute parsing depth limit of `200` items.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](advanced.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task get · regular](../task_get/regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
