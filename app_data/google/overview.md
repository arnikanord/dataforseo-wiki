---
type: Concept
title: App data - Google - Overview
description: Documentation for App data - Google - Overview
resource: https://docs.dataforseo.com/v3/app_data/google/overview
tags: [app_data, google, overview]
timestamp: 2026-07-05T19:09:31.417Z
---
<!-- AUTO:breadcrumbs -->
Up: [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google App Data API retrieves structured data from the Google Play platform, including search rankings, top app charts, detailed application metadata, and user reviews. It emulates precise location and language settings in a sandbox-supported, two-step POST/GET request sequence to deliver highly accurate, non-personalized mobile app intelligence.

---

### Important Parameters

* **`keyword`** *(string)*: The target search term used to retrieve a ranked list of applications (specific to the App Searches endpoint).
* **`app_id`** *(string)*: The unique identifier of the target mobile application on Google Play, required for fetching app details and reviews.
* **`app_collection`** *(string)*: The specific top chart or category collection used to retrieve ranked application lists.
* **`location`** *(string)*: The geographical location parameter used to emulate localized search results.
* **`language`** *(string)*: The language parameter used to localize the returned content and reviews.
* **`postback_url` / `pingback_url`** *(string)*: Optional callback URLs used to automatically receive payloads or completion notifications once task execution is complete.

---

### Constraints

* **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute.
* **Batch Size**: Each POST request can contain a maximum of 100 individual tasks.
* **Execution Flow**: Standard data retrieval requires two distinct steps (submitting a POST task, followed by calling a GET endpoint or using postback/pingback URLs), with options for "Normal" or "High" execution priorities.

<!-- AUTO:child-links -->
## Pages in this section

- [categories](categories.md)
- [languages](languages.md)
- [locations](locations.md)
- [app info](app_info/index.md)
- [app list](app_list/index.md)
- [app listings](app_listings/index.md)
- [app reviews](app_reviews/index.md)
- [app searches](app_searches/index.md)
<!-- /AUTO:child-links -->
