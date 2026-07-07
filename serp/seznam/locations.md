---
type: Concept
title: Serp - Seznam - Locations
description: Documentation for Serp - Seznam - Locations
resource: https://docs.dataforseo.com/v3/serp/seznam/locations
tags: [serp, seznam, locations]
timestamp: 2026-07-05T17:53:46.312Z
---
<!-- AUTO:breadcrumbs -->
Up: [seznam overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Seznam Locations API

The Seznam Locations API allows you to retrieve a complete list of geographic locations supported by the Seznam search engine for setting up SERP tasks, with the option to filter results by country. Your DataForSEO account is not charged for executing this API call.

#### Endpoint
`GET https://api.dataforseo.com/v3/serp/seznam/locations`  
`GET https://api.dataforseo.com/v3/serp/seznam/locations/$country`

#### Import Parameters & Constraints

*   **`country`** (string, optional): The two-letter country ISO code used to filter the location list (e.g., `us`, `cz`). It can be passed directly as a path parameter in the URL.
*   **Geographic Restrictions**: All locations within Russia and Belarus are unsupported and unavailable.
*   **Parent Location Constraint**: Matching locations utilizing the `location_code_parent` field is not recommended, as parent-level results (Region and Country) are widely unsupported for search engine SERP tasks.
