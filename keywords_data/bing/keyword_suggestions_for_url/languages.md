---
type: Concept
title: Keywords data - Bing - Keyword suggestions for url - Languages
description: Documentation for Keywords data - Bing - Keyword suggestions for url - Languages
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/languages
tags: [keywords_data, bing, keyword_suggestions_for_url, languages]
timestamp: 2026-07-05T18:20:47.129Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bing Languages for Keyword Suggestions for URL API

This API retrieves the complete list of languages supported by the Bing Ads API for URL-based keyword suggestions. Calling this endpoint allows you to programmatically determine valid language codes to use when generating keyword suggestions from URL data.

*   **HTTP Method:** `GET`
*   **Endpoint:** `https://api.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/languages`
*   **Cost:** Free (your account will not be charged for using this API)

#### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | array | Array containing the results of the request, including general execution metadata. |
| `tasks.result` | array | Contains the list of supported language objects. |
| `tasks.result.language_name` | string | The full name of the supported language (e.g., "English"). |
| `tasks.result.language_code` | string | The language code formatted according to the [ISO 639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) standard (e.g., "en"). |

#### Constraints & Requirements

*   **Authentication:** Requires Basic Authentication using your DataForSEO credentials passed inside the `Authorization` header.
*   **Response Format:** Always returns JSON-encoded data containing a `status_code` indicating the API task status (e.g., `20000` for success).
