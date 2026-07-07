---
type: Concept
title: Business data - Google - Locations
description: Documentation for Business data - Google - Locations
resource: https://docs.dataforseo.com/v3/business_data/google/locations
tags: [business_data, google, locations]
timestamp: 2026-07-05T19:20:06.114Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Business Data Locations API retrieves a list of supported geographical locations used for targeting search queries. Users can return the full list or filter results dynamically by passing a specific country ISO code.

### Important Parameters

| Parameter | Type | Position | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `country` | string | URL Path | Optional | Specifies the 2-letter country ISO code (e.g., `us`, `gb`) to filter the returned list of locations by country. |

### Constraints & Rules
* **Geographical Restrictions:** All locations in Russia and Belarus are unsupported and unavailable.
* **Pricing Constraints:** This specific GET API call is free of charge and will not deduct funds from your account. 
* **Authentication:** Requires Basic Authentication using your DataForSEO API credentials in the header.
