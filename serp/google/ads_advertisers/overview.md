---
type: Concept
title: Serp - Google - Ads advertisers - Overview
description: Documentation for Serp - Google - Ads advertisers - Overview
resource: https://docs.dataforseo.com/v3/serp/google/ads_advertisers/overview
tags: [serp, google, ads_advertisers, overview]
timestamp: 2026-07-05T17:31:11.203Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Ads Advertisers API

The Google Ads Advertisers API retrieves advertiser data from the Google Ads Transparency platform based on specific keywords and locations. It supports the Standard method (POST/GET) for desktop results on Windows and offers normal and high priority execution speeds.

#### Important Parameters

*   **`keyword`** *(string, Required)*: The search term or advertiser name to query.
*   **`location`** *(string/integer, Required)*: The target location name or location code to filter the search results.
*   **`postback_url`** *(string, Optional)*: A URL to receive the payload automatically once the task is completed; restricts data retrieval to the `advanced` function.
*   **`pingback_url`** *(string, Optional)*: A URL to receive a notification ping once the task is completed.

#### Constraints

*   **Platform Restriction**: Results are only available for `desktop` and `windows` desktop environments.
*   **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute, with a maximum of 100 tasks per individual POST request.
*   **Delivery Method**: Supports only the Standard (asynchronous) method requiring separate POST and GET requests unless postback/pingback is configured.

<!-- AUTO:child-links -->
## Pages in this section

- [locations](locations.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
