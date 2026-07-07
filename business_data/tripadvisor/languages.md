---
type: Concept
title: Business data - Tripadvisor - Languages
description: Documentation for Business data - Tripadvisor - Languages
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/languages
tags: [business_data, tripadvisor, languages]
timestamp: 2026-07-05T19:29:55.713Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](overview.md) · [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Tripadvisor Languages API

This API endpoints allows you to retrieve a complete list of languages supported by the DataForSEO Tripadvisor Business Data API. It is a free utility call designed to help you map correct language parameters for subsequent Tripadvisor data requests.

* **Endpoint:** `GET https://api.dataforseo.com/v3/business_data/tripadvisor/languages`
* **Pricing:** This API call is completely free and your account will not be charged.

#### Important Response Parameters

* **`tasks`** *(array)*: Contains the execution details of the requested task.
  * **`result`** *(array)*: The payload array containing the supported language objects.
    * **`language_name`** *(string)*: The full name of the supported language (e.g., "English").
    * **`language_code`** *(string)*: The 2-letter language code formatted according to the [ISO 639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) standard.

#### Constraints and Requirements

* **Authentication:** Requires HTTP Basic Authentication using your DataForSEO credentials (`login` and `password`) passed in the request header.
* **Headers:** Request headers must include `"Content-Type: application/json"`.
