---
type: Concept
title: Keywords data - Google ads - Status
description: Documentation for Keywords data - Google ads - Status
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/status
tags: [keywords_data, google_ads, status]
timestamp: 2026-07-05T18:09:35.635Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](overview.md) · [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This GET endpoint checks the update status of Google Ads keyword data to verify if data for the previous month is available. It returns the exact date of the latest update along with the newest month and year available for monthly search volumes and related metrics.

### Endpoint Details
* **Method & URL**: `GET https://api.dataforseo.com/v3/keywords_data/google_ads/status`
* **Authentication**: HTTP Basic Auth (using DataForSEO API credentials)
* **Pricing**: Free (Your account will not be charged)

### Key Response Parameters

| Field Name | Type | Description | Constraints / Formats |
| :--- | :--- | :--- | :--- |
| `actual_data` | boolean | Indicates whether Google has updated keyword data for the previous month. | `true` or `false` |
| `date_update` | string | The date of the latest Google Ads data update. | ISO Date format, e.g., `"2020-05-15"` |
| `last_year_in_monthly_searches` | integer | The latest year for which search volume data is currently available. | Four-digit year, e.g., `2021` |
| `last_month_in_monthly_searches` | integer | The latest month for which search volume data is currently available. | Integer from `1` to `12` |
