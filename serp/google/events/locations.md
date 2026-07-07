---
type: Concept
title: Serp - Google - Events - Locations
description: Documentation for Serp - Google - Events - Locations
resource: https://docs.dataforseo.com/v3/serp/google/events/locations
tags: [serp, google, events, locations]
timestamp: 2026-07-05T17:21:15.418Z
---
<!-- AUTO:breadcrumbs -->
Up: [events overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Events Locations API

This API endpoint retrieves the full list of supported Google search locations for tracking events data. It is primarily used to acquire precise geo-targeting parameters, including location names and parent codes, to pass into Google Events SERP requests.

---

### API Endpoint

*   **HTTP Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/serp/google/events/locations`
*   **Authentication:** Basic Auth (using your DataForSEO credentials as `login:password`)

---

### Constraints

*   **Geographic Restrictions:** Locations within Russia and Belarus are not supported due to service suspensions.
*   **Data Updates:** The location database is updated periodically (latest database referenced: June 10, 2026).

---

### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `location_code` | integer | The unique identifier for the specific location. |
| `location_name` | string | The full geographic name of the location (e.g., `"Vienna International Airport,Lower Austria,Austria"`). |
| `location_code_parent` | integer | The code of the direct parent administrative division or country. |
| `country_iso_code` | string | The two-letter ISO country code associated with the location. |
| `location_type` | string | The classification of the location entity (e.g., Airport, City, Province). |
