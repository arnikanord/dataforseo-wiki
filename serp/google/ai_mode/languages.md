---
type: Concept
title: Serp - Google - Ai mode - Languages
description: Documentation for Serp - Google - Ai mode - Languages
resource: https://docs.dataforseo.com/v3/serp/google/ai_mode/languages
tags: [serp, google, ai_mode, languages]
timestamp: 2026-07-05T17:14:56.225Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai mode overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API retrieves the list of languages supported by Google's AI Mode for SERP. By calling this resource, users receive a JSON-encoded array containing the language names and their corresponding ISO 639-1 codes.

### API Endpoint
*   **HTTP Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/serp/google/ai_mode/languages`

### Key Parameters & Constraints

#### Headers
*   **Authorization:** Required (Basic Auth using your DataForSEO credentials formatted as `Basic base64(login:password)`).
*   **Content-Type:** `application/json`

#### Important Response Fields
*   **`tasks[].result`** (array): Contains the returned language objects.
    *   **`language_name`** (string): The plain-text name of the language.
    *   **`language_code`** (string): The standardized 2-character language code matching the **ISO 639-1** specification.
*   **`status_code`** (integer): Task and general status identifier (e.g., successful completions return task-specific status codes).

### Pricing & Constraints
*   **Cost:** Free (Account credentials are required, but zero credits are charged for calling this lookup endpoint).
