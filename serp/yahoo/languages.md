---
type: Concept
title: Serp - Yahoo - Languages
description: Documentation for Serp - Yahoo - Languages
resource: https://docs.dataforseo.com/v3/serp/yahoo/languages
tags: [serp, yahoo, languages]
timestamp: 2026-07-05T17:51:25.114Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a structured list of supported languages and their corresponding codes for the Yahoo Search Engine Results Page (SERP). It is a free utility tool that helps developers fetch the correct parameters required for localized Yahoo search queries.

### API Endpoint
*   **HTTP Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/serp/yahoo/languages`

### Important Constraints & Parameters
*   **Authentication:** Requires Basic Authentication via your DataForSEO credentials (passed as a Base64 encoded string in the `Authorization` header).
*   **Pricing:** Your account is not charged for calling this API endpoint.
*   **Response Headers:** `Content-Type: application/json` must be specified in the request.
*   **Output Structure:** The key payload is returned inside the `tasks[].result` array, which contains the following critical fields:
    *   `language_name` (string): The English representation of the language.
    *   `language_code` (string): The standardized language code formatted according to the **ISO 639-1** standard.
