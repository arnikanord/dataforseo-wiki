---
type: Concept
title: Serp - Yahoo - Locations
description: Documentation for Serp - Yahoo - Locations
resource: https://docs.dataforseo.com/v3/serp/yahoo/locations
tags: [serp, yahoo, locations]
timestamp: 2026-07-05T17:51:10.641Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API allows you to retrieve a comprehensive list of supported geographic locations for Yahoo SERP tasks. You can fetch the entire dataset or filter the locations by a specific country to target your search engine optimization tasks precisely.

### Key Parameters
* **`country`** (string, optional): The ISO country code (e.g., `us`) used to filter the list of retrieved locations. Internally, this can be passed either as a path parameter in the GET query or within the payload object.

### Constraints
* **Geographic Restrictions**: All locations within Russia and Belarus are unsupported across all DataForSEO services. 
* **Protocol & Authentication**: All requests require Basic Authentication utilizing your DataForSEO credentials (your API login and password).
