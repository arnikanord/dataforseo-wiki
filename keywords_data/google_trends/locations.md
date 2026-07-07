---
type: Concept
title: Keywords data - Google trends - Locations
description: Documentation for Keywords data - Google trends - Locations
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/locations
tags: [keywords_data, google_trends, locations]
timestamp: 2026-07-05T18:23:40.641Z
---
<!-- AUTO:breadcrumbs -->
Up: [google trends overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google Trends Locations API

This API endpoints allow you to retrieve the completed list of supported Google Trends locations, which can be optionally filtered by country. Your account will not be charged for querying this configuration endpoint.

## Endpoint URLs
*   **Get all locations:** `GET https://api.dataforseo.com/v3/keywords_data/google_trends/locations`
*   **Get locations filtered by country:** `GET https://api.dataforseo.com/v3/keywords_data/google_trends/locations/$country`

## Important Parameters

| Parameter | Type | Required/Optional | Description |
| :--- | :--- | :--- | :--- |
| `country` | string | Optional | A 2-letter ISO country code used to filter the list of locations (e.g., `us`). |

## Constraints & Rules
*   **Unsupported Locations:** All locations within Russia and Belarus are completely unsupported and unavailable.
*   **Authentication:** Requires Basic Authentication using your DataForSEO credentials (`login` and `password`).
