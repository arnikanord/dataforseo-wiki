---
type: Concept
title: Dataforseo labs - Locations and languages
description: Documentation for Dataforseo labs - Locations and languages
resource: https://docs.dataforseo.com/v3/dataforseo_labs/locations_and_languages
tags: [dataforseo_labs, locations_and_languages]
timestamp: 2026-07-05T18:32:56.611Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### DataForSEO Labs Locations and Languages API

This endpoint retrieves a complete list of locations and corresponding supported languages for search engines available in the DataForSEO Labs API. Your account is not charged for requesting data from this endpoint.

#### **Endpoint Info**
- **Endpoint:** `GET  https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`
- **Headers:** 
  - `Authorization`: Basic (using your DataForSEO credentials)
  - `Content-Type`: `application/json`

#### **Constraints & Limitations**
- **Supported Sources:** Currently supporting Google and Bing. 
- **Geographic Restrictions:** Due to the invasion of Ukraine, all locations in Russia and Belarus are unsupported.
- **Search Engine Limitations:** Amazon and Bing locations/languages are currently limited to the United States and English.
- **Location Types:** Only locations with a `location_type` of `Country` are supported; therefore, `location_code_parent` will always return `null`.

#### **Important Response Fields**
* **`location_code`** (integer): The unique numeric code of the location.
* **`country_iso_code`** (string): The two-letter ISO country code.
* **`available_languages`** (array): Supported languages for a specific location.
  * **`language_code`** (string): ISO 639-1 language code.
  * **`available_sources`** (array): Supported sources for the location-language combination (e.g., `google`, `bing`).
