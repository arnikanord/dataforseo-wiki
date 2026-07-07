---
type: Concept
title: App data - Google - App listings - Search - Live
description: Documentation for App data - Google - App listings - Search - Live
resource: https://docs.dataforseo.com/v3/app_data/google/app_listings/search/live
tags: [app_data, google, app_listings, search, live]
timestamp: 2026-07-05T19:14:24.537Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Google App Listings Search Results

This API endpoint allows you to search and retrieve listings of apps published on Google Play matching specific keywords and categories, together with metadata such as ratings, install counts, and developer details. Currently, results are only available for the United States (location code `2840`).

#### API Information
* **Endpoint:** `POST https://api.dataforseo.com/v3/app_data/google/app_listings/search/live`
* **Content-Type:** `application/json`

#### Most Important Parameters

* **`categories`** (array of strings, optional)  
  Specifies the app categories to search within. You can define **up to 10 categories**.
* **`title`** (string, optional)  
  Keywords that must occur in the app's title. Maximum limit of **200 characters**.
* **`description`** (string, optional)  
  Keywords that must occur in the app's description. Maximum limit of **200 characters**.
* **`filters`** (array, optional)  
  An array containing **up to 8 logical filtering rules** (e.g., `["item.rating.value", ">", 4.5]`) using supported operators like `< `, `>`, `=`, `like`, etc.
* **`order_by`** (array of strings, optional)  
  Specifies the sorting rules for the results. You can define **no more than 3 sorting rules** in a single request (e.g., `["item.installs_count,asc"]`).
* **`limit`** (integer, optional)  
  The maximum number of returned apps in a response. Default is `100`; maximum value is `1000`.
* **`offset_token`** (string, optional)  
  A string token returned in previous responses used to securely paginate through over 100,000 results while avoiding timeout issues.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
