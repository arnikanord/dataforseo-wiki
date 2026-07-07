---
type: Concept
title: Keywords data - Dataforseo trends - Locations
description: Documentation for Keywords data - Dataforseo trends - Locations
resource: https://docs.dataforseo.com/v3/keywords_data/dataforseo_trends/locations
tags: [keywords_data, dataforseo_trends, locations]
timestamp: 2026-07-05T18:25:40.615Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### DataForSEO Trends Locations API

This API endpoint retrieves the complete list of supported geographical locations for DataForSEO Trends. Users can fetch all available locations globally or filter the output by passing a specific country ISO code.

#### Key Constraints & Pricing
* **Pricing**: Your account will not be charged for using this API.
* **Geographic Scope**: The minimum supported geographic scope for the DataForSEO Trends API is the country level.
* **Exclusions**: Due to political sanctions, all locations within Russia and Belarus are completely unsupported.

#### Request Parameters

| Parameter | Type | Position | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `country` | string | Path / Body | Optional | Filter locations by the 2-letter ISO country code (e.g., `us`). |

#### Key Response Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `location_code` | integer | Unique identifier for the specific location. |
| `location_name` | string | Full name of the location. |
| `location_code_parent` | integer | Identifier of the parent/superordinate location. |
| `country_iso_code` | string | The 2-letter ISO country code. |
| `location_type` | string | Location target type as designated by Google (e.g., Country, State, City). |
