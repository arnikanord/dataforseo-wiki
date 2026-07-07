---
type: Concept
title: Serp - Google - Ads search - Locations
description: Documentation for Serp - Google - Ads search - Locations
resource: https://docs.dataforseo.com/v3/serp/google/ads_search/locations
tags: [serp, google, ads_search, locations]
timestamp: 2026-07-05T17:32:56.323Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads search overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Ads Search Locations API

The Google Ads Search Locations API retrieves a list of supported geographical target locations and their metadata for Google search advertisements. This service is resource-free, meaning your DataForSEO account will not be charged for using this endpoint.

#### Most Important Parameters & Constraints

*   **HTTP Method & Endpoint:** `GET https://api.dataforseo.com/v3/serp/google/ads_search/locations`
*   **Authentication:** Requires Basic Authentication using your DataForSEO API-access credentials.
*   **Geographical Constraints:** Locations in **Russia** and **Belarus** are no longer supported across any DataForSEO services.
*   **Key Response Fields:**
    *   `tasks[0].result[].location_code` (integer): The unique identifier for the targeting location.
    *   `tasks[0].result[].location_name` (string): The full name of the location.
    *   `tasks[0].result[].location_code_parent` (integer): Parent location ID code (e.g., links a city to its parent state/region).
    *   `tasks[0].result[].country_iso_code` (string): Standardized ISO country code.
    *   `tasks[0].result[].location_type` (string): Classification type of the location (e.g., Airport, State, City).
