---
type: Concept
title: Serp - Google - Autocomplete - Live - Advanced
description: Documentation for Serp - Google - Autocomplete - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/autocomplete/live/advanced
tags: [serp, google, autocomplete, live, advanced]
timestamp: 2026-07-05T17:28:20.712Z
---
<!-- AUTO:breadcrumbs -->
Up: [autocomplete overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

The Google Autocomplete Advanced API retrieves real-time, location-specific search keyword suggestions directly from Google as users type. It provides detailed metadata including suggestion relevance, types, and highlighting, custom-tailored to different search clients.

### API Endpoint
`POST https://api.dataforseo.com/v3/serp/google/autocomplete/live/advanced`

### Key Constraints & Limits
*   **Rate Limits:** Up to 2,000 API calls per minute, with exactly 1 task permitted per payload.
*   **Characters:** The `keyword` field is strictly limited to a maximum of 700 characters.

### Important Parameters

#### Required Parameters (One of each pair)
*   `keyword` (string): The seed search term to generate autocomplete suggestions.
*   `location_code` (integer) OR `location_name` (string): The target location for localized search suggestions (e.g., `2840` or `"London,England,United Kingdom"`).
*   `language_code` (string) OR `language_name` (string): The language of the search engine interface (e.g., `"en"` or `"English"`).

#### Optional Parameters
*   `cursor_pointer` (integer): Allows simulating autocomplete suggestions based on the cursor's specific index in the search input.
*   `client` (string): Filters predictions based on a specific entry source (e.g., `"gws-wiz"`, `"chrome-omni"`, `"safari"`, or `"youtube"`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
