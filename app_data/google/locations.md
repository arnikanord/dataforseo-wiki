---
type: Concept
title: App data - Google - Locations
description: Documentation for App data - Google - Locations
resource: https://docs.dataforseo.com/v3/app_data/google/locations
tags: [app_data, google, locations]
timestamp: 2026-07-05T19:10:10.610Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This API endpoint provides a list of Google locations supported in the DataForSEO App Data API, which can optionally be filtered by country. It is a free-of-charge GET request that returns JSON-encoded metadata including location names, unique location codes, parent locations, and ISO country codes.

### Important Parameters & Constraints

*   **Endpoint URLs**:
    *   `GET https://api.dataforseo.com/v3/app_data/google/locations` (Returns all supported locations)
    *   `GET https://api.dataforseo.com/v3/app_data/google/locations/$country` (Filters locations by a specific country)
*   **Authentication**: Requires Basic Authentication using your DataForSEO API credentials in the header.
*   **Response Constraints**: 
    *   The Google App Listings Search endpoint and Google Play Listings Database currently only support the `United States` (location code `2840`).
    *   All locations within Russia and Belarus are unsupported and unavailable.
