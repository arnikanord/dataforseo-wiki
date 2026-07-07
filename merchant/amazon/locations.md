---
type: Concept
title: Merchant - Amazon - Locations
description: Documentation for Merchant - Amazon - Locations
resource: https://docs.dataforseo.com/v3/merchant/amazon/locations
tags: [merchant, amazon, locations]
timestamp: 2026-07-05T19:01:06.411Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](overview.md) · [merchant overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API returns a list of supported Amazon locations that can be used to target and filter tasks within DataForSEO's Merchant API. Users can retrieve the entire list of geographic locations or narrow results down to a specific country using an ISO country code.

---

### Important Parameters

#### Request Parameters
*   **`country`** (string, optional): A 2-letter country ISO code used to filter the location results (e.g., `us`). This can be passed either as a URL path parameter (`/locations/$country`) or inside the request payload.

#### Key Response Fields
*   **`location_code`** (integer): The unique numeric identifier for the specific location.
*   **`location_name`** (string): The full name of the location (e.g., `"90290,California,United States"`).
*   **`country_iso_code`** (string): The 2-letter ISO code representing the country.

---

### Constraints and Business Rules
*   **Endpoint Availability:** Supports both general GET requests (`https://api.dataforseo.com/v3/merchant/amazon/locations`) and country-filtered requests (`https://api.dataforseo.com/v3/merchant/amazon/locations/$country`).
*   **Pricing:** Your account is not charged for querying this locations API endpoint.
*   **Geographic Restrictions:** Due to geopolitically-enforced blocks, all locations in Russia and Belarus are unsupported and unavailable across this and all other DataForSEO services.
