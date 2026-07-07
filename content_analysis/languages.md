---
type: Concept
title: Content analysis - Languages
description: Documentation for Content analysis - Languages
resource: https://docs.dataforseo.com/v3/content_analysis/languages
tags: [content_analysis, languages]
timestamp: 2026-07-05T18:58:56.509Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The List of Languages for Content Analysis API retrieves the comprehensive list of languages supported by DataForSEO's content analysis tool. This utility endpoint helps developers identify valid languages and their corresponding ISO codes to use in subsequent API requests.

### Endpoint
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/content_analysis/languages`

### Constraints & Important Information
*   **Cost:** Free. Your DataForSEO account will not be charged for calling this API.
*   **Authentication:** Requires Basic Authentication using your DataForSEO API credentials (encoded in `Base64` as `"login:password"`).
*   **Headers:** `Content-Type: application/json` is required.

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks.[].result.[].language_name` | string | The full name of the supported language (e.g., "English"). |
| `tasks.[].result.[].language_code` | string | The language code formatted according to the [ISO 639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) standard. |
| `status_code` | integer | The status code of the response. A value of `20000` indicates a successful transaction. |
