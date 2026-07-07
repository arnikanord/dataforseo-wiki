---
type: Concept
title: Dataforseo labs - Google - App competitors - Live
description: Documentation for Dataforseo labs - Google - App competitors - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/app_competitors/live
tags: [dataforseo_labs, google, app_competitors, live]
timestamp: 2026-07-05T18:41:56.013Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of competitor mobile applications on Google Play that share organic search keyword rankings with a target app. It provides detailed ranking metrics, organic search position distributions, search volumes, and keyword intersections for identified competitors.

---

### Important Parameters

#### Request Parameters (POST)
*   `app_id` (string, **Required**): The unique package identifier of the target Google Play app (e.g., `org.telegram.messenger`).
*   `location_name` or `location_code` (string/integer, **Required**): Target location. **Note:** Currently supports **United States** (`2840`) only.
*   `language_name` or `language_code` (string, **Required**): Target language. **Note:** Currently supports **English** (`en`) only.
*   `filters` (array, *Optional*): Used to filter results based on metrics (e.g., `["intersections", ">=", 500]`). Accepts up to 8 filters combined with logical operators.
*   `order_by` (array, *Optional*): Defines the sorting rules for results (e.g., `["intersections,desc"]`). Maximum of 3 sorting rules.
*   `limit` (integer, *Optional*): The maximum number of returned applications. Default is `100`, maximum is `1000`.

---

### Constraints
*   **Location and Language Limits:** Only United States (`location_code: 2840`) and English (`language_code: "en"`) are supported at this time.
*   **Rate Limits:** Users can submit up to 2,000 API requests per minute.
*   **Authentication:** Requires Basic Authentication using credentials provided in the DataForSEO API dashboard.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
