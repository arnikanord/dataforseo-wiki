---
type: Concept
title: App data - Apple - App listings - Search - Live
description: Documentation for App data - Apple - App listings - Search - Live
resource: https://docs.dataforseo.com/v3/app_data/apple/app_listings/search/live
tags: [app_data, apple, app_listings, search, live]
timestamp: 2026-07-05T19:18:35.519Z
---
<!-- AUTO:breadcrumbs -->
Up: [apple overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a real-time list of iOS applications published on the Apple App Store, filtered by title, description, and categories. It returns detailed application metadata including identifier, user rating, price, size, and developer information.

### Primary Endpoint
`POST https://api.dataforseo.com/v3/app_data/apple/app_listings/search/live`

### Key Parameters

* **`categories`** (array, optional): Up to 10 App Store categories used to filter matching app listings.
* **`title`** (string, optional): Search keyword within the app's title; maximum 200 characters.
* **`description`** (string, optional): Search keyword within the app's description; maximum 200 characters.
* **`filters`** (array, optional): Rules to narrow results (maximum 8 filters per request) using logical and comparison operators.
* **`order_by`** (array, optional): Sorting rules (maximum 3 rules per request) matching properties in the filters array (e.g., `["item.rating.value,desc"]`).
* **`limit`** (integer, optional): Maximum number of returned apps (Default: `100`, Maximum: `1000`).
* **`offset_token`** (string, optional): Pagination token used for subsequent identical requests when fetching more than 10,000 results.

### Constraints & Important Notes
* Data is currently restricted exclusively to the **United States** (location code `2840`).
* The system supports a maximum rate limit of **2000 API calls per minute**.
* Request payloads must be JSON-formatted (UTF-8) and passed inside a generic task array structure.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
