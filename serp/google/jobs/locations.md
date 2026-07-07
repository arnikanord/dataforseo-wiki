---
type: Concept
title: Serp - Google - Jobs - Locations
description: Documentation for Serp - Google - Jobs - Locations
resource: https://docs.dataforseo.com/v3/serp/google/jobs/locations
tags: [serp, google, jobs, locations]
timestamp: 2026-07-05T17:26:07.320Z
---
<!-- AUTO:breadcrumbs -->
Up: [jobs overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Jobs Locations API Description
This API allows users to retrieve the list of supported locations for the Google Jobs Serp API. It is used to get geographical details such as location codes, names, parent folders, and types to target queries effectively.

### API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/serp/google/jobs/locations`

### Key Response Parameters

| Parameter | Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `location_code` | `integer` | Required | Unique identifier for the specific location. |
| `location_name` | `string` | Required | Full geographical name of the location. |
| `location_code_parent` | `integer` | Optional | Code of the parent/superordinate location. |
| `country_iso_code` | `string` | Required | Two-letter ISO country code. |
| `location_type` | `string` | Required | Type categorization of the location (e.g., City, State, Airport). |

### Important Constraints & Rules
* **Geographical Restrictions:** All locations in Russia and Belarus are not supported and have been removed.
* **Authentication:** Requires Basic Authentication using your DataForSEO API credentials (passed in the header).
