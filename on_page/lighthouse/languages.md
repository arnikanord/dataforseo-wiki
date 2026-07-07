---
type: Concept
title: On page - Lighthouse - Languages
description: Documentation for On page - Lighthouse - Languages
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/languages
tags: [on_page, lighthouse, languages]
timestamp: 2026-07-05T18:51:06.214Z
---
<!-- AUTO:breadcrumbs -->
Up: [lighthouse overview](overview.md) · [on page overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### OnPage Lighthouse Languages API

This API endpoint retrieves the list of supported languages for the OnPage Lighthouse API, allowing you to match language names with their corresponding codes. It provides structured JSON data containing language metadata without charging your account balance.

* **HTTP Method:** `GET`
* **Endpoint URL:** `https://api.dataforseo.com/v3/on_page/lighthouse/languages`

#### Authentication
* **Type:** Basic Authentication
* **Credentials:** Requires an API `login` and `password` passed in the `Authorization` header as a Base64-encoded string.

#### Key Constraints & Features
* **Pricing:** Free of charge (your account will not be billed for calling this endpoint).
* **Format:** Returns a standard JSON response envelope containing a `tasks` array.

#### Key Response Parameters
The API returns a JSON object where the most important payload is nested within the `tasks[].result` array:

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks[].result[].language_name` | string | The full name of the supported language (e.g., "English"). |
| `tasks[].result[].language_code` | string | The language code formatted according to the **ISO 639-1** standard (e.g., "en"). |
| `status_code` | integer | General status of the response (success is typically represented by `20000`). |
