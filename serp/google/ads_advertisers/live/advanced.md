---
type: Concept
title: Serp - Google - Ads advertisers - Live - Advanced
description: Documentation for Serp - Google - Ads advertisers - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/ads_advertisers/live/advanced
tags: [serp, google, ads_advertisers, live, advanced]
timestamp: 2026-07-05T17:32:34.540Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads advertisers overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Ads Advertisers SERP API provides real-time search engine results displaying advertisers running campaigns on Google Ads, sourcing data directly from the Google Ads Transparency platform. It returns details on various advertising entities based on target location and keyword parameters.

---

### Key Parameters

*   **`keyword`** (string) — **Required.** The key term to search for (up to 700 characters). Special characters must be URL-encoded (e.g., `%` should be `%25`, and `+` should be `%2B`).
*   **`location_name`** (string) — *Optional.* The full name of the geographical location (e.g., `London,England,United Kingdom`). Only one location criteria can be used.
*   **`location_code`** (integer) — *Optional.* The numeric identifier of the search engine location (e.g., `2840`). Only one location criteria can be used.
*   **`location_coordinate`** (string) — *Optional.* GPS coordinates for target targeting (e.g., `52.6178549,-155.352142`). Only one location criteria can be used.
*   **`priority`** (integer) — *Optional.* Task execution speed priority. High priority (`2`) incurs higher charges than normal priority (`1`, default).
*   **`tag`** (string) — *Optional.* A custom identifier up to 255 characters to track and match the API request with its response.

---

### Constraints & Limitations

*   **HTTP Request Format:** All POST payload data must be formatted as JSON with UTF-8 encoding.
*   **Batch Limitations:** You can submit up to 2,000 API calls per minute, but each Live SERP API request can contain only one task.
*   **Location Selectors:** If `location_name`, `location_code`, and `location_coordinate` parameters are all omitted, the search defaults to covering all available globally registered locations.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
