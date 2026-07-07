---
type: Concept
title: Merchant - Google - Locations
description: Documentation for Merchant - Google - Locations
resource: https://docs.dataforseo.com/v3/merchant/google/locations
tags: [merchant, google, locations]
timestamp: 2026-07-05T19:05:50.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [merchant overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Shopping Locations API retrieves a list of supported geographical locations for setting up Google Merchant tasks. It allows developers to fetch all valid locations globally or filter results by a specific country.

### API Endpoints
* **Get All Locations:** `GET https://api.dataforseo.com/v3/merchant/google/locations`
* **Get Locations by Country:** `GET https://api.dataforseo.com/v3/merchant/google/locations/$country`

### Constraints & Important Notes
* **Country Exclusions:** All locations in Russia and Belarus are unsupported and unavailable.
* **Cost:** Using this documentation/location endpoint is free of charge (your account balance will not be charged).

### Parameters

| Parameter | Type | Position | Required/Optional | Description |
| :--- | :--- | :--- | :--- | :--- |
| `country` | string | Path / Query | Optional | Two-letter ISO country code used to filter the list of locations (e.g., `us`). |
