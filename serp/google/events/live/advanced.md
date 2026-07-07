---
type: Concept
title: Serp - Google - Events - Live - Advanced
description: Documentation for Serp - Google - Events - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/events/live/advanced
tags: [serp, google, events, live, advanced]
timestamp: 2026-07-05T17:22:20.926Z
---
<!-- AUTO:breadcrumbs -->
Up: [events overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Events SERP Advanced API

This API provides real-time search engine results page (SERP) data from Google Events Search for specific keywords inside a targeted location. Please note that this service only supports search results in the English language and is optimized exclusively for desktop operating systems.

#### Key Parameters

*   `keyword` (string) - **Required.** The search term to retrieve events for (up to 700 characters). Special characters must be properly encoded (e.g., `%25` for `%` and `%2B` for `+`).
*   `location_code` (integer) - **Required** if `location_name` or `location_coordinate` is not specified. Code specifying the target geolocation.
*   `location_name` (string) - **Required** if `location_code` or `location_coordinate` is not specified. Full name of the geographic target (e.g., `Los Angeles,California,United States`).
*   `location_coordinate` (string) - **Required** if `location_code` or `location_name` is not specified. Exact GPS coordinates in the `"latitude,longitude,radius"` format.
*   `date_range` (string) - *Optional.* Filters event results by timeframe. Allowed values: `today`, `tomorrow`, `week`, `weekend`, `next_week`, `month`, `next_month`.
*   `depth` (integer) - *Optional.* Number of results to parse from the SERP. Default is `10`; maximum is `200`.

#### Constraints & Benchmarks

*   **Rate Limits:** Users can send up to 2,000 API calls per minute, with a maximum of one task allowed per live request.
*   **Operating System Support:** The `os` parameter is restricted to desktop options only (`windows` or `macos`).
*   **Billing/Pricing:** Accounts are charged per SERP payload, billed in increments of up to 10 results. Setting the `depth` parameter above 10 may incur additional charges depending on the volume of returned events.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
