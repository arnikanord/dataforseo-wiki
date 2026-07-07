---
type: Concept
title: Dataforseo labs - Google - Domain rank overview - Live
description: Documentation for Dataforseo labs - Google - Domain rank overview - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/domain_rank_overview/live
tags: [dataforseo_labs, google, domain_rank_overview, live]
timestamp: 2026-07-05T18:34:36.216Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides comprehensive ranking and traffic volume data derived from both organic and paid Google Search results for a specified domain. It allows users to analyze domain ranking distributions in SERPs alongside estimated monthly traffic metrics.

### Key Parameters

* **`target`** (string) — **Required**: The target domain name (e.g., `dataforseo.com`). It must be specified without `https://` and `www.`.
* **`location_name`** / **`location_code`** (string / integer) — *Optional*: The geographical target name (e.g., `"United Kingdom"`) or system ID (e.g., `2840`). Omit of both defaults to all locations.
* **`language_name`** / **`language_code`** (string / string) — *Optional*: The target language name (e.g., `"English"`) or system code (e.g., `"en"`). Omit of both defaults to all languages.
* **`ignore_synonyms`** (boolean) — *Optional*: If set to `true`, highly similar synonym-based keywords are excluded from calculations. Default is `false`.
* **`limit`** (integer) — *Optional*: The maximum number of returned results per domain. Default is `100`; maximum is `1000`.

### Constraints and Limits

* **Format**: All POST payload requests must be structured in JSON format with UTF-8 encoding.
* **Rate Limits**: Users are limited to a maximum of 2,000 API calls per minute and up to 30 simultaneous requests.
* **Input Restrictions**: The domain string in the `target` parameter must exclude protocol (`https://`) and sub-domain (`www.`) prefixes.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
