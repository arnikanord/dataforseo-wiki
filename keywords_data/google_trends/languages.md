---
type: Concept
title: Keywords data - Google trends - Languages
description: Documentation for Keywords data - Google trends - Languages
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/languages
tags: [keywords_data, google_trends, languages]
timestamp: 2026-07-05T18:23:57.005Z
---
<!-- AUTO:breadcrumbs -->
Up: [google trends overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint allows you to retrieve a comprehensive list of all languages supported by the Google Trends API. It is a free utility endpoint used to fetch the proper language names and their corresponding ISO codes for structuring localized queries.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/google_trends/languages`

### Constraints & Pricing
* **Cost:** 0.00 USD (Your account will not be charged for using this API).
* **Authentication:** Requires HTTP Basic Authentication using your DataForSEO credentials (`login` and `password`).
* **Headers:** Must include `Content-Type: application/json`.

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | array | Contains the status and metadata of the requested task. |
| `tasks[].result` | array | Contains the list of supported Google Trends languages. |
| `tasks[].result[].language_name` | string | Format-friendly name of the language (e.g., `English`). |
| `tasks[].result[].language_code` | string | The language code formatted according to the [ISO 639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) standard. |
