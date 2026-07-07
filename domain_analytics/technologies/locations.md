---
type: Concept
title: Domain analytics - Technologies - Locations
description: Documentation for Domain analytics - Technologies - Locations
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/locations
tags: [domain_analytics, technologies, locations]
timestamp: 2026-07-05T18:28:46.620Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](overview.md) · [domain analytics overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Domain Analytics Technologies Locations API

This API endpoint retrieves a list of supported geographical locations for the Domain Analytics Technologies service, which can be used to filter or localize technology-related domain data. The response provides names and standard ISO codes of active target countries.

#### Endpoint Information
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/domain_analytics/technologies/locations`
* **Cost:** Free of charge (Your account will not be charged for using this API).

#### Important Constraints
* **Geographic Restrictions:** Locations in Russia and Belarus are not supported across any DataForSEO services and are excluded from the results.
* **Authentication:** Requires Basic Authentication using your DataForSEO credentials (`login` and `password` encoded in Base64).

#### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks.[].result.[].location_name` | string | The full name of the supported location (e.g., "United States"). |
| `tasks.[].result.[].country_iso_code` | string | The two-letter ISO country code of the location (e.g., "US"). |
