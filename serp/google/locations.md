---
type: Concept
title: Serp - Google - Locations
description: Documentation for Serp - Google - Locations
resource: https://docs.dataforseo.com/v3/serp/google/locations
tags: [serp, google, locations]
timestamp: 2026-07-05T17:11:36.026Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The SERP Google Locations List API retrieves a list of supported geographical locations for setting Google search engine tasks. This API call is entirely free of charge and allows you to fetch all supported locations or filter them by a specific country using an ISO code.

---

### Important Parameters & Constraints

#### **Path Parameter**
*   **`country`** *(string, optional)*: The ISO country code (e.g., `us`) used to filter the location list. 
    *   *Endpoint format:* `https://api.dataforseo.com/v3/serp/google/locations/$country`

#### **Constraints & Key Rules**
*   **Disabled Locations**: Due to geopolitical restrictions, all locations in **Russia** and **Belarus** are no longer supported.
*   **Authentication**: Requires Basic Authentication headers using your DataForSEO API credentials in `login:password` format encoded in Base64.
