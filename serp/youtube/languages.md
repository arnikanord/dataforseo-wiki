---
type: Concept
title: Serp - Youtube - Languages
description: Documentation for Serp - Youtube - Languages
resource: https://docs.dataforseo.com/v3/serp/youtube/languages
tags: [serp, youtube, languages]
timestamp: 2026-07-05T17:43:37.514Z
---
<!-- AUTO:breadcrumbs -->
Up: [youtube overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### YouTube Languages API

This API retrieves the full list of languages supported by DataForSEO for YouTube SERP tracking, including their corresponding names and ISO 639-1 codes. Making requests to this endpoint is free of charge and does not deduct funds from your account.

#### API Endpoint
*   **Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/serp/youtube/languages`

#### Key Constraints
*   **Authentication:** Requires HTTP Basic Authentication using your DataForSEO API credentials in the header (`Authorization: Basic [credentials]`).
*   **Response Format:** Always returned as a JSON-encoded payload containing a standard `tasks` array.

#### Important Output Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks.result.language_name` | string | The full English name of the supported language (e.g., "English"). |
| `tasks.result.language_code` | string | The 2-letter language code corresponding to the [ISO 639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) standard. |
| `status_code` | integer | Status indicator where `20000` indicates a successful task execution. |
