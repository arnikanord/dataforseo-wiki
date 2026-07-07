---
type: Concept
title: App data - Google - Categories
description: Documentation for App data - Google - Categories
resource: https://docs.dataforseo.com/v3/app_data/google/categories
tags: [app_data, google, categories]
timestamp: 2026-07-05T19:09:50.908Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Play App Categories API

This endpoint retrieves the complete list of supported Google Play app categories available in the DataForSEO database. It helps developers map and structure app data requests according to standard Google Play classifications.

*   **HTTP Method:** `GET`
*   **Endpoint:** `https://api.dataforseo.com/v3/app_data/google/categories`

#### Principal Parameters & Attributes

| Parameter/Field | Type | Description |
| :--- | :--- | :--- |
| `Authorization` | header (string) | Required. HTTP Basic Authentication header using your DataForSEO credentials (`login:password` converted to Base64). |
| `Content-Type` | header (string) | Required. Must be set to `application/json`. |
| `tasks` | array (response) | Contains a unique task UUID, execution status code, and metadata for the request. |
| `tasks.result` | array (response) | Holds the final payload containing the full list of category string identifiers under the `categories` array. |

#### Constraints
*   **Pricing:** Your account will not be charged for calling this configuration endpoint ($0.00 cost).
*   **Authentication:** Requires a valid API username and password sourced from the DataForSEO API access dashboard.
