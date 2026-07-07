---
type: Concept
title: Domain analytics - Technologies - Languages
description: Documentation for Domain analytics - Technologies - Languages
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/languages
tags: [domain_analytics, technologies, languages]
timestamp: 2026-07-05T18:28:56.803Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](overview.md) · [domain analytics overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Domain Analytics Technologies Languages API

This GET API retrieves a comprehensive list of languages supported by the Domain Analytics Technologies database. Your account will not be charged when requesting this reference dataset.

#### Endpoint
`GET https://api.dataforseo.com/v3/domain_analytics/technologies/languages`

#### Key Constraints
* **Authentication:** Required via HTTP Basic Auth utilizing your DataForSEO API credentials (login and password).
* **Headers:** Must include `"Content-Type: application/json"`.

#### Output Parameters (Result Object Details)
* **`language_name`** (string): The full name of the supported language.
* **`language_code`** (string): The standard two-letter language code normalized according to the ISO 639-1 specification.
