---
type: Concept
title: Dataforseo labs - Google - Bulk app metrics - Live
description: Documentation for Dataforseo labs - Google - Bulk app metrics - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/bulk_app_metrics/live
tags: [dataforseo_labs, google, bulk_app_metrics, live]
timestamp: 2026-07-05T18:41:26.226Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides ranking metrics, organic search volumes, and keyword position distributions for up to 1,000 Google Play Store applications in a single request. Results are computed in real-time and are structured to present organic performance metrics across different rank tiers.

---

### Method and Endpoint
- **HTTP Method:** `POST`
- **Sandbox / Production URL:** `https://api.dataforseo.com/v3/dataforseo_labs/google/bulk_app_metrics/live`
- **Content-Type:** `application/json` (UTF-8)

---

### Grouped Parameters & Constraints

#### Required Post Parameters
* **`app_ids`** *(array of strings)*
  - **Description:** A list of unique Google Play application package identifiers (found in the app's store URL).
  - **Constraints:** Maximum of 1,000 IDs per request.
* **Location targeting:** You must specify either `location_name` or `location_code`.
  - **`location_name`** *(string)*: Must be set to `"United States"`. No other locations are currently supported.
  - **`location_code`** *(integer)*: Must be set to `2840` (United States).
* **Language targeting:** You must specify either `language_name` or `language_code`.
  - **`language_name`** *(string)*: Must be set to `"English"`. No other languages are currently supported.
  - **`language_code`** *(string)*: Must be set to `"en"`.

#### Optional Parameters
* **`tag`** *(string)*
  - **Description:** A custom, user-defined identifier to track and match the API task.
  - **Constraints:** Maximum of 255 characters.

#### API Constraints
* **Rate Limit:** Up to 2,000 API calls per minute.
* **Supported Scopes:** US location (`2840`/`United States`) and English language (`en`/`English`) only.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
