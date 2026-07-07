---
type: Concept
title: Business data - Google - Languages
description: Documentation for Business data - Google - Languages
resource: https://docs.dataforseo.com/v3/business_data/google/languages
tags: [business_data, google, languages]
timestamp: 2026-07-05T19:20:15.812Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Business Data API - List of Languages

This API retrieves the full list of supported languages for the Google Business Data suite. It allows developers to identify valid language names and their corresponding ISO 639-1 codes to form accurate, localized API queries.

#### API Endpoint
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/business_data/google/languages`

#### Critical Parameters & Constraints

*   **Authentication:** Requires Basic Authentication using your DataForSEO credentials (passed as a Base64 encoded string in the `Authorization` header).
*   **Headers:** Must include `'Content-Type: application/json'`.
*   **Pricing:** Your account is not charged for calling this specific endpoint (`0.00 USD` cost).
*   **Response Format:** Returns a JSON object with a `tasks` array. Inside the `tasks.result` payload, the relevant schema elements are:
    *   `language_name` (string): The plain English name of the language.
    *   `language_code` (string): The standardized language code formatted according to **ISO 639-1** constraints.
