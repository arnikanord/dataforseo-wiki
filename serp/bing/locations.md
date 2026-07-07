---
type: Concept
title: Serp - Bing - Locations
description: Documentation for Serp - Bing - Locations
resource: https://docs.dataforseo.com/v3/serp/bing/locations
tags: [serp, bing, locations]
timestamp: 2026-07-05T17:40:37.218Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### SERP Bing Locations List API

This API endpoints allow you to retrieve the complete list of supported geographic search locations for Bing. You can optionally filter this list by a specific country to narrow down your results.

#### Important Parameters & Constraints

*   **Endpoint Alternatives**: 
    *   `GET https://api.dataforseo.com/v3/serp/bing/locations` (Returns all locations)
    *   `GET https://api.dataforseo.com/v3/serp/bing/locations/$country` (Filters locations by country)
*   **`country`** *(string, optional)*: The two-letter country ISO code (e.g., `us`) used to filter the location list. Passed as a path parameter.
*   **Geographic Restrictions**: Locations in Russia and Belarus are not supported across any DataForSEO services.
*   **Response Payload Structure**: Returns a JSON object containing a `tasks` array. Inside each task's `result` array, geographic metadata is provided, including `location_code` (integer), `location_name` (string), `location_code_parent` (integer), and `location_type` (string).
