---
type: Concept
title: Serp - Google - Ads advertisers - Locations
description: Documentation for Serp - Google - Ads advertisers - Locations
resource: https://docs.dataforseo.com/v3/serp/google/ads_advertisers/locations
tags: [serp, google, ads_advertisers, locations]
timestamp: 2026-07-05T17:31:26.717Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads advertisers overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves a comprehensive list of supported geographic locations for Google Ads Advertisers setups within DataForSEO's SERP API. It helps developers map location codes, parent locations, and ISO country codes to construct precise geo-targeted search requests.

### Endpoint
`GET https://api.dataforseo.com/v3/serp/google/ads_advertisers/locations`

### Important Constraints
* **Geographic Restrictions**: Due to the ongoing invasion of Ukraine, all locations in **Russia** and **Belarus** are explicitly unsupported across all DataForSEO services.
* **Authentication**: Requires Basic HTTP Authentication via your DataForSEO API credentials.

### Key Output Parameters
| Parameter | Type | Description |
| :--- | :--- | :--- |
| `location_code` | integer | Unique identifier for the specific location |
| `location_name` | string | Full name of the location (e.g., `"Vienna International Airport,Lower Austria,Austria"`) |
| `location_code_parent` | integer | Code of the superordinate location (e.g., the province or country code) |
| `country_iso_code` | string | Two-letter ISO country code of the location |
| `location_type` | string | Categorization of the location (e.g., City, Airport, State) |
