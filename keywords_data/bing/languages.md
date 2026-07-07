---
type: Concept
title: Keywords data - Bing - Languages
description: Documentation for Keywords data - Bing - Languages
resource: https://docs.dataforseo.com/v3/keywords_data/bing/languages
tags: [keywords_data, bing, languages]
timestamp: 2026-07-05T18:15:07.233Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This API endpoint retrieves the complete list of languages supported by the Bing Ads API for keywords data. It returns JSON-encoded metadata containing available language names and their corresponding ISO 639-1 codes at no cost to your account.

### Endpoint Information
- **Method:** `GET`
- **Path:** `https://api.dataforseo.com/v3/keywords_data/bing/languages`
- **Authentication:** Basic Auth (`login` and `password` as API credentials encoded in Base64)

### Important Constraints
- **Billing:** Your account will not be charged for calling this API (`cost` is 0 USD).
- **Endpoint Exclusions:** Keyword Performance endpoints require a different locations and languages list; this endpoint is strictly for standard keyword data.

### Key Response Parameters

| Parameter | Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `status_code` | integer | Must be `20000` for success | Represents the overall API status criteria. |
| `tasks` | array | Contains 1 task object | Contains metadata and results of the request. |
| `tasks[].result` | array | Array of language items | Holds the objects with available language structures. |
| `tasks[].result[].language_name`| string | Standard name | The literal name of the language (e.g., "English"). |
| `tasks[].result[].language_code`| string | ISO 639-1 Format | The two-letter code for the supported language (e.g., "en"). |
