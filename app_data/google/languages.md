---
type: Concept
title: App data - Google - Languages
description: Documentation for App data - Google - Languages
resource: https://docs.dataforseo.com/v3/app_data/google/languages
tags: [app_data, google, languages]
timestamp: 2026-07-05T19:10:26.017Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This GET endpoint retrieves the list of Google languages supported by the DataForSEO App Data API. The response is returned as a JSON-encoded array of supported language names and their corresponding ISO 639-1 codes.

### API Endpoint
`GET https://api.dataforseo.com/v3/app_data/google/languages`

### Important Parameters & Response Fields

#### Request Headers
* **`Authorization`** (string, required): Basic authorization credentials (use your DataForSEO login and password encoded in Base64).
* **`Content-Type`** (string, required): Must be set to `application/json`.

#### Key Response fields
* **`tasks`** (array): An array containing the API task details.
  * **`result`** (array): Contains the actual language data returned.
    * **`language_name`** (string): The full name of the supported language (e.g., "English").
    * **`language_code`** (string): The standardized language code formatted according to the ISO 639-1 standard (e.g., "en").

### Constraints & Pricing
* **Pricing:** Your account is not charged for calling this API endpoint ($0.00 cost).
* **Format Constraints:** The returned `language_code` is restricted strictly to ISO 639-1 standards.
