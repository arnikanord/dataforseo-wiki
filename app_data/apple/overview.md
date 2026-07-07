---
type: Concept
title: App data - Apple - Overview
description: Documentation for App data - Apple - Overview
resource: https://docs.dataforseo.com/v3/app_data/apple/overview
tags: [app_data, apple, overview]
timestamp: 2026-07-05T19:14:31.235Z
---
<!-- AUTO:breadcrumbs -->
Up: [app data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Apple App Data API

The Apple App Data API provides programmatic access to comprehensive mobile application metadata, search rankings, top charts, and user reviews from the App Store. It enables developers to monitor competitor performance and gather audience insights by emulating highly accurate, location-specific and language-specific search results.

### Important Parameters
* **`keyword`** *(Required for App Searches)*: The specific search term used to retrieve ranking applications.
* **`app_id`** *(Required for App Info & App Reviews)*: The unique identifier of the target App Store application.
* **`app_collection`** *(Required for App List)*: The collection identifier used to pull applications from top charts.
* **`location`** *(Optional)*: Geographic parameter to localize search and ranking results.
* **`language`** *(Optional)*: Language parameter to filter reviews, metadata, and search results.
* **`postback_url` / `pingback_url`** *(Optional)*: Endpoints for receiving automated webhook notifications or payloads upon task completion.

### Constraints
* **Rate Limits**: A maximum of 2,000 combined POST and GET API calls are allowed per minute.
* **Batch Limits**: Each POST request must contain no more than 100 individual tasks.
* **Data Retrieval**: Supports the Standard method only, requiring separate POST (to set tasks) and GET (to retrieve results) requests if webhooks are not implemented.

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
