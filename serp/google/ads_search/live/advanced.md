---
type: Concept
title: Serp - Google - Ads search - Live - Advanced
description: Documentation for Serp - Google - Ads search - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/ads_search/live/advanced
tags: [serp, google, ads_search, live, advanced]
timestamp: 2026-07-05T17:34:16.217Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads search overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Ads Search Advanced SERP API

The Live Google Ads Search Advanced API provides detailed information on advertisers and running ads sourced directly from the Google Ads Transparency platform. It delivers real-time, localized search results detailing campaign attributes like ad formats, running schedules, and associated advertiser profiles.

#### Global Constraints
* **Authentication**: Basic Authentication containing your DataForSEO credentials is required. 
* **Request Limits**: Maximum of 2,000 API calls per minute; each live request can contain only one task.
* **Pricing**: Billed per single SERP task containing up to 40 results.

#### Vital Parameters
* `target` (*string*): The domain name associated with the advertiser. **Required if `advertiser_ids` is not specified.**
* `advertiser_ids` (*array of strings*): Array of up to 25 unique Google Ads advertiser identifiers. **Required if `target` is not specified.**
* `location_code` (*integer*) / `location_name` (*string*) / `location_coordinate` (*string*): Geographic targeting fields. If none are specified, the API searches globally across all available locations.
* `platform` (*string*): The targeted advertising network. Accepted values: `all` (default), `google_play`, `google_maps`, `google_search`, `google_shopping`, `youtube`.
* `format` (*string*): The layout type of the creative. Accepted values: `all`, `text`, `image`, `video`.
* `depth` (*integer*): Parsing depth limit (default: `40`, maximum: `120`). Setting this threshold over 40 may result in additional SERP charges.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
