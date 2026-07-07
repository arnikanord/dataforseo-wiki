---
type: Concept
title: Keywords data - Google ads - Locations
description: Documentation for Keywords data - Google ads - Locations
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/locations
tags: [keywords_data, google_ads, locations]
timestamp: 2026-07-05T18:09:46.113Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint retrieves a structured list of geographic locations used for targeting in Google Ads keywords research. Users can fetch all supported locations or selectively filter them by appending a specific country to the request path.

### Important Parameters

* **`country`** (string, path parameter): An optional parameter appended to the URL (e.g., `/locations/$country`) to filter results by a specific country's ISO code or name.

### Constraints

* **Exclusions**: The location type `Okrug` is completely unsupported.
* **Geographic Restrictions**: Due to current regional restrictions, all locations in Russia and Belarus are unsupported.
* **Postal Codes**: Although postal codes can be submitted within task setups, the API will not return data for tasks using them.
