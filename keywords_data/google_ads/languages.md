---
type: Concept
title: Keywords data - Google ads - Languages
description: Documentation for Keywords data - Google ads - Languages
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/languages
tags: [keywords_data, google_ads, languages]
timestamp: 2026-07-05T18:09:55.117Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Ads Languages API

This API endpoint retrieves the complete list of languages integrated with and supported by the DataForSEO Keywords Data API. It allows developers to programmatically identify valid language names and codes required for filtering and targeting Google Ads keyword query requests.

* **Endpoint:** `GET https://api.dataforseo.com/v3/keywords_data/google_ads/languages`
* **Pricing/Cost:** Free (Account will not be charged for calling this API)

#### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | array | Contains task-related metadata detailing the processing status, execution time, and system metrics. |
| `tasks[].result` | array | Holds the array of returned language entities. |
| `tasks[].result[].language_name` | string | The full name of the supported language (e.g., "English"). |
| `tasks[].result[].language_code` | string | The standardized language identifier code conforming to the ISO 639-1 format. |

#### Constraints and Requirements
* **Authentication:** Requires Basic Authentication using your DataForSEO credentials (`login` and `password` encoded in Base64).
* **Headers:** Requests must include the `'Content-Type: application/json'` header.
