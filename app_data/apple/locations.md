---
type: Concept
title: App data - Apple - Locations
description: Documentation for App data - Apple - Locations
resource: https://docs.dataforseo.com/v3/app_data/apple/locations
tags: [app_data, apple, locations]
timestamp: 2026-07-05T19:14:55.207Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](overview.md) · [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Apple Locations API

This GET endpoint retrieves the list of supported Apple App Store country locations used within the DataForSEO App Data API. Requests are free of charge, and the returned database provides key lookup codes required to configure targeting for app store listing queries.

## Endpoint
`GET https://api.dataforseo.com/v3/app_data/apple/locations`

## Important Parameters & Constraints

*   **Authentication:** Requires HTTP Basic Authentication using your DataForSEO API credentials.
*   **Geographic Coverage constraints:** 
    *   Currently, the *Apple App Listings Search* and *App Store Listings Database* endpoints only support the **United States** (location code `2840`).
    *   All locations in **Russia** and **Belarus** are completely unsupported across all DataForSEO services.
*   **Location Types:** The `location_name_parent` field will always return `null` because this API currently supports **countries only**.
