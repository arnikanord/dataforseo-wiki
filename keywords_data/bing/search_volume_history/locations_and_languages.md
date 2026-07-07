---
type: Concept
title: Keywords data - Bing - Search volume history - Locations and languages
description: Documentation for Keywords data - Bing - Search volume history - Locations and languages
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume_history/locations_and_languages
tags: [keywords_data, bing, search_volume_history, locations_and_languages]
timestamp: 2026-07-05T18:16:46.222Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This GET endpoint retrieves the list of locations and languages supported by the Bing ‘Search Volume History’ API to help structure your queries correctly. The response returns a JSON-encoded array containing language names, language codes (ISO 639-1), and their corresponding available location codes and names.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/bing/search_volume_history/locations_and_languages`

### Important Parameters & Response Fields

| Parameter / FieldName | Type | Location | Description |
| :--- | :--- | :--- | :--- |
| `Authorization` | string | Header | **Required.** Basic authentication header compiled from your DataForSEO credentials (`login:password` in base64). |
| `tasks` | array | Response | Array containing details about the requested task and its execution status. |
| `result` | array | Response | Contains the supported languages and their nested valid geographic locations. |
| `language_code` | string | Response | The ISO 639-1 code of the supported language (e.g., `en`, `es`). |
| `available_locations` | array | Response | List of location objects containing `location_code` (integer IDs) and `country_iso_code` compatible with the language. |

### Constraints and Pricing
* **Pricing:** Your account is not charged for calling this service ($0 cost).
* **Format:** The response is returned strictly as JSON-encoded data.
* **Authentication:** Requires `Basic` Authorization header.
