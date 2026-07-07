---
type: Concept
title: Keywords data - Clickstream data - Locations and languages
description: Documentation for Keywords data - Clickstream data - Locations and languages
resource: https://docs.dataforseo.com/v3/keywords_data/clickstream_data/locations_and_languages
tags: [keywords_data, clickstream_data, locations_and_languages]
timestamp: 2026-07-05T18:27:06.106Z
---
<!-- AUTO:breadcrumbs -->
Up: [clickstream data overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves the complete list of locations and languages supported by the DataForSEO Clickstream Data API. It allows users to identify valid geographical targets, though all locations in Russia and Belarus are excluded.

### API Endpoint

* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/keywords_data/clickstream_data/locations_and_languages`

### Constraints & Important Notes

* **Geographic Exclusion:** All locations within Russia and Belarus are completely unsupported and omitted.
* **Location Type:** The only supported `location_type` returned by this API is `Country` (parent location codes will always return `null`).
* **Pricing:** This is a free endpoint; no fees are charged to your account for calling it.
* **Authentication:** Requires HTTP Basic Authentication using your DataForSEO API credentials.

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `location_code` | Integer | Unique identifier for the supported location. |
| `location_name` | String | Full name of the location. |
| `country_iso_code` | String | Two-letter ISO country code. |
| `location_type` | String | Type of location (always returns `Country`). |
| `available_languages` | Array | List of supported languages for the corresponding location, including `language_name` and `language_code` (ISO 639-1). |
