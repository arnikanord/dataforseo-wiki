---
type: Concept
title: Business data - Business listings - Locations
description: Documentation for Business data - Business listings - Locations
resource: https://docs.dataforseo.com/v3/business_data/business_listings/locations
tags: [business_data, business_listings, locations]
timestamp: 2026-07-05T19:19:06.212Z
---
<!-- AUTO:breadcrumbs -->
Up: [business listings overview](overview.md) · [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The List of Locations for Business Listings API retrieves a comprehensive JSON list of supported geographic locations along with the business count for each location in the database. This endpoint is free of charge and helps developers identify valid locations to target when using related DataForSEO Business Data APIs.

### Endpoint

`GET https://api.dataforseo.com/v3/business_data/business_listings/locations/{$country_iso_code}`
*(Note: Can also be called on the root `/locations` path with country/location filters in the request body depending on client implementation).*

### Important Parameters

* **`$country_iso_code`** (Path Parameter, optional string): The 2-letter ISO country code (e.g., `gb` or `us`) used to filter list results to a specific region.
* **`Authorization`** (Request Header, required string): Basic access authentication using your DataForSEO credentials in string format `login:password` encoded in Base64.
* **`Content-Type`** (Request Header, required string): Must be set to `application/json`.

### Constraints

* All locations within **Russia and Belarus are explicitly unsupported** and unavailable across all platform APIs.
* API access requires valid credentials generated via the DataForSEO dashboard.
