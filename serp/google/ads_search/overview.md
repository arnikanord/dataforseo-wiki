---
type: Concept
title: Serp - Google - Ads search - Overview
description: Documentation for Serp - Google - Ads search - Overview
resource: https://docs.dataforseo.com/v3/serp/google/ads_search/overview
tags: [serp, google, ads_search, overview]
timestamp: 2026-07-05T17:32:42.217Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Ads Search API retrieves advertising data from the Google Ads Transparency platform, delivering the top 40 search engine results for a specified advertiser ID or target domain. It supports the Standard method for data retrieval, allowing users to create tasks via POST requests and collect results via GET requests, or automate delivery using postback/pingback URLs.

### Important Parameters
* **`advertiser_id`**: The unique identifier of the advertiser (retrievable via the Google Ads Advertisers endpoint) used to filter search results. 
* **`target`**: The target domain name used as an alternative filter to retrieve related advertisements.
* **`depth`**: Specifies the number of results to return (default is 40). Setting this value above the default increases the task cost incrementally (e.g., a depth of 45 counts as 2 tasks).
* **`pingback_url` / `postback_url`**: Optional callback URLs used to receive notifications or automated payload delivery upon task completion.

### Constraints
* **Platform Limitations**: The API exclusively provides search results for `desktop` and `windows` platforms.
* **Rate Limits**: Users are restricted to a maximum of 2,000 combined POST and GET API calls per minute.
* **Batch Size**: Each POST request can contain a maximum of 100 tasks.

<!-- AUTO:child-links -->
## Pages in this section

- [locations](locations.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
