---
type: Concept
title: Keywords data - Bing - Locations
description: Documentation for Keywords data - Bing - Locations
resource: https://docs.dataforseo.com/v3/keywords_data/bing/locations
tags: [keywords_data, bing, locations]
timestamp: 2026-07-05T18:14:55.516Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the complete list of geographic locations supported by the Bing Ads API for keyword data operations. It is a free utility endpoint that helps developers identify valid location codes, types, and parent-child location relationships required for target filtering.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/bing/locations`

### Constraints & Important Notes
*   **Geographic Restrictions:** Due to regulatory policies, all locations in Russia and Belarus are unsupported and unavailable.
*   **Endpoint Specificity:** This endpoint provides locations for general Bing Keyword Data. Keyword Performance endpoints of the Bing Ads API use a separate list of locations.
*   **No Cost:** Calling this endpoint does not deduct credits from your DataForSEO account balance.

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks.[].result.[].location_code` | Integer | The unique ID of the supported location. |
| `tasks.[].result.[].location_name` | String | The full, formatted name of the location. |
| `tasks.[].result.[].location_code_parent` | Integer | The ID of the superordinate (parent) location, if applicable. |
| `tasks.[].result.[].country_iso_code` | String | The two-letter ISO country code associated with the location. |
| `tasks.[].result.[].location_type` | String | The classification of the location (e.g., City, State, Airport). |
