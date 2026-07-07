---
type: Concept
title: Business data - Tripadvisor - Locations
description: Documentation for Business data - Tripadvisor - Locations
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/locations
tags: [business_data, tripadvisor, locations]
timestamp: 2026-07-05T19:29:46.110Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](overview.md) · [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Tripadvisor Business Data API: List of Locations

This API allows you to retrieve a complete list of supported geographical locations for the Tripadvisor Business Data API. Users can access the entire dataset or filter the locations by a specific country to find valid location codes for setting up Google-free business data search tasks.

## Important Parameters

* **`country`** *(string, optional)*: A 2-letter ISO country code (e.g., `us`, `gb`) passed as a URL path parameter to filter the returned list of locations by a specific country.

## Constraints

* **Supported Location Types**: Only `City` and `Region` location types are supported by this API.
* **Geographic Restrictions**: Locations in Russia and Belarus are not supported across any DataForSEO services.
