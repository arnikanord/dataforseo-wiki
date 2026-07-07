---
type: Concept
title: Content analysis - Locations
description: Documentation for Content analysis - Locations
resource: https://docs.dataforseo.com/v3/content_analysis/locations
tags: [content_analysis, locations]
timestamp: 2026-07-05T18:58:45.311Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a structured lists of supported geographic locations for conducting content analysis. Your account will not be charged for using this service.

### API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/content_analysis/locations`

### Constraints & Rules
* **Authentication:** Requires Basic Authentication using your DataForSEO credentials (`login` and `password`).
* **Geographical Restrictions:** Locations within Russia and Belarus are not supported across any DataForSEO services.

### Key Output Parameters
The response returns a JSON-encoded object with a `tasks` array containing:

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks[].result[].location_name` | string | The full name of the supported geographical location. |
| `tasks[].result[].country_iso_code` | string | The standard ISO country code representing the location. |
| `status_code` | integer | General API status code (20000 denotes a successful operation). |
