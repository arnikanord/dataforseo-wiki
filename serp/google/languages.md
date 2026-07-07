---
type: Concept
title: Serp - Google - Languages
description: Documentation for Serp - Google - Languages
resource: https://docs.dataforseo.com/v3/serp/google/languages
tags: [serp, google, languages]
timestamp: 2026-07-05T17:11:50.615Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a complete list of supported languages for Google search engine results pages (SERPs). Calling this GET endpoint is free, and the returned language data contains standard names mapped to their respective ISO 639-1 codes.

### API Endpoint
`GET https://api.dataforseo.com/v3/serp/google/languages`

### Important Parameters & Constraints

*   **Authentication (Required)**: Requires HTTP Basic Authentication using API credentials (encoded in Base64) passed in the `Authorization` header.
*   **Pricing Constraint**: Calling this specific API endpoint will not charge your account balance (0 cost).  
*   **Output Formats**: In addition to JSON responses, pre-compiled CSV lists are available for Google, Bing, Yahoo, and YouTube.
*   **Key Response Fields**:
    *   `language_name` (string): The human-readable name of the language.
    *   `language_code` (string): The standardized language code conforming to the ISO 639-1 format.
