---
type: Concept
title: Keywords data - Bing - Search volume - Live
description: Documentation for Keywords data - Bing - Search volume - Live
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume/live
tags: [keywords_data, bing, search_volume, live]
timestamp: 2026-07-05T18:16:30.536Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves real-time Bing search volume, historical trends (up to 24 months), cost-per-click (CPC), and paid search competition data. Unlike the standard queued process, the Live method delivers instant results within a single request-response cycle.

### Endpoint
*   **Method:** `POST`
*   **URL:** `https://api.dataforseo.com/v3/keywords_data/bing/search_volume/live`

### Key Parameters & Constraints

#### Request Headers
*   **Authorization:** Basic authentication using DataForSEO credentials.
*   **Content-Type:** `application/json`

#### Request Body (Array of Task Objects)
*   `keywords` (Array of Strings, **Required**): Up to 1,000 keywords per request. Individual keywords cannot exceed 100 characters and are automatically lowercased.
*   `location_name`  |  `location_code`  |  `location_coordinate` (String/Integer, **Required**): Must provide exactly one of these parameters to specify geographic targeting.
*   `language_name`  |  `language_code` (String, **Required**): Must provide exactly one of these parameters to specify targeting language (supported values: `English`/`en`, `French`/`fr`, `German`/`de`).
*   `device` (String, Optional): Filters traffic source. Options: `all` (default), `mobile`, `desktop`, `tablet`.
*   `date_from` / `date_to` (String, Optional): `"yyyy-mm-dd"` format. Custom date range limits query between 1 to 24 months ago. Defaults to the last 12 months.
*   `search_partners` (Boolean, Optional): Set to `true` to include syndication networks (Yahoo, AOL, and partner sites). Defaults to `false`.

### API Limits
*   **Rate Limit:** Up to 2,000 API calls per minute.
*   **Pricing:** Charged per individual POST request, regardless of whether 1 or 1,000 keywords are sent in the payload.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
