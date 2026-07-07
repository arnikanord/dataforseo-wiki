---
type: Concept
title: Keywords data - Bing - Keyword performance - Locations and languages
description: Documentation for Keywords data - Bing - Keyword performance - Locations and languages
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_performance/locations_and_languages
tags: [keywords_data, bing, keyword_performance, locations_and_languages]
timestamp: 2026-07-05T18:19:46.416Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This GET endpoint retrieves the complete list of locations and languages supported by the Bing Keyword Performance endpoints within the DataForSEO Keywords Data API. It allows users to verify compatible geographic and language pairings required for constructing subsequent keyword research tasks.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/bing/keyword_performance/locations_and_languages`

### Important Constraints & API Information
* **Cost:** Free of charge (your account will not be billed for querying this endpoint).
* **Authentication:** Requires `Basic Authentication` using your DataForSEO API credentials.
* **Content-Type:** `application/json`

### Important Response Parameters

Below are the most critical fields returned in the JSON payload:

| Field | Type | Description |
| :--- | :--- | :--- |
| `tasks[].result[].language_name` | string / integer | The descriptive name of the supported language. |
| `tasks[].result[].language_code` | string | The language code used in API requests (e.g., `en`). |
| `tasks[].result[].available_locations` | array | Contains all geographic locations supported in combination with the specific language. |
| `tasks[].result[].available_locations[].location_code` | string | Unique identifiers for locations. |
| `tasks[].result[].available_locations[].location_type` | string | The depth of the location (Possible values: `Country`, `Region`). |
