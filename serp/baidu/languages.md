---
type: Concept
title: Serp - Baidu - Languages
description: Documentation for Serp - Baidu - Languages
resource: https://docs.dataforseo.com/v3/serp/baidu/languages
tags: [serp, baidu, languages]
timestamp: 2026-07-05T17:49:10.541Z
---
<!-- AUTO:breadcrumbs -->
Up: [baidu overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the full list of supported languages for Baidu Search Engine Results Page (SERP) tasks. Using this service is entirely free of charge, and it provides JSON-formatted output containing language names and their respective ISO 639-1 codes.

### API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/serp/baidu/languages`

### Important Parameters & Constraints

#### Headers
* **Authorization** (string, *Required*): Basic Authentication. Requires your DataForSEO API credentials formatted as `base64(login:password)`.
* **Content-Type** (string, *Required*): Must be set to `application/json`.

#### Key Response Fields
* **tasks** (array): Contains details of the executed task.
  * **result** (array): Array containing the available language options.
    * **language_name** (string): The full name of the language (e.g., "English").
    * **language_code** (string): The standard language code formatted according to the ISO 639-1 standard (e.g., "en").
