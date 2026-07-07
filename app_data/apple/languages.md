---
type: Concept
title: App data - Apple - Languages
description: Documentation for App data - Apple - Languages
resource: https://docs.dataforseo.com/v3/app_data/apple/languages
tags: [app_data, apple, languages]
timestamp: 2026-07-05T19:15:10.618Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](overview.md) · [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Apple Languages API

This endpoint retrieves the list of Apple App Store languages supported by the DataForSEO App Data API. It allows you to obtain language names and their corresponding ISO 639-1 codes for accurate localization queries.

---

### API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/app_data/apple/languages`

---

### Constraints & Important Parameters

* **Authentication:** Requires HTTP Basic Authentication (`login` and `password` credentials from the DataForSEO dashboard).
* **Header Requirements:** Must include `Content-Type: application/json`.
* **Cost:** Free of charge ($0.00 USD).
* **Primary Response Fields:**
  * **`tasks` (Array):** Contains metadata about the completed query.
  * **`result` (Array):** Contains the payload list of supported languages.
    * **`language_name` (String):** Name of the language (e.g., "English").
    * **`language_code` (String):** Two-letter language code normalized according to the **ISO 639-1** standard.
