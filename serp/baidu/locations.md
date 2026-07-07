---
type: Concept
title: Serp - Baidu - Locations
description: Documentation for Serp - Baidu - Locations
resource: https://docs.dataforseo.com/v3/serp/baidu/locations
tags: [serp, baidu, locations]
timestamp: 2026-07-05T17:48:55.518Z
---
<!-- AUTO:breadcrumbs -->
Up: [baidu overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Baidu Locations API

The Baidu Locations API retrieves a comprehensive list of supported geographical locations used for configuring Baidu SERP tasks. It supports filtering results by country using ISO codes and provides direct database access via a downloadable CSV file.

### API Endpoints
* **Get All Locations:** `GET https://api.dataforseo.com/v3/serp/baidu/locations`
* **Get Locations by Country:** `GET https://api.dataforseo.com/v3/serp/baidu/locations/$country`

### Key Parameters and Constraints

#### Request Parameters
* **`country`** *(string, optional)*: The 2-letter ISO country code used to filter the locations list (e.g., `us`).

#### Constraints & Domain Logic
* **Location Support:** Only the `City` location type is supported for all countries except China, where both `City` and `Country` levels are supported.
* **Parent Matching:** Users should not attempt to match locations by the `location_code_parent` field, as `Region` and `Country` level results are unsupported by the Baidu SERP API for most countries.
* **Geopolitical Restrictions:** All locations in Russia and Belarus are entirely unsupported.
