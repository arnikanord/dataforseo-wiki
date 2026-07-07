---
type: Concept
title: App data - Overview
description: Documentation for App data - Overview
resource: https://docs.dataforseo.com/v3/app_data/overview
tags: [app_data, overview]
timestamp: 2026-07-05T19:09:21.215Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The App Data API provides comprehensive, localized rankings, ratings, reviews, and collection data for mobile applications on Google Play and Apple App Store. Utilizing the Standard data retrieval method, users can programmatically request data via POST calls and retrieve structured search engine results or raw HTML pages once processed.

### Important Parameters
* **`language` / `location`** (Required/Core): Specific parameters used to emulate localized app search results with high accuracy.
* **`pingback_url` / `postback_url`** (Optional): Webhook destinations used to receive notifications or payload results automatically once tasks are completed.
* **`postback_url` function types** (Conditional): Must be defined as `advanced` or `html` if a postback URL is specified. 
* **Priority level** (Optional): Specifies task execution speed, selectable as either `Normal` or `High` priority.

### Constraints
* **Rate Limits**: Up to 2,000 total POST and GET API calls per minute.
* **Payload Limits**: Each POST request can contain a maximum of 100 individual tasks.
* **Format Restrictions**: The HTML function endpoint is exclusively supported for the Google App Data API (not available for Apple).

<!-- AUTO:child-links -->
## Pages in this section

- [apple](apple/overview.md)
- [google](google/overview.md)
<!-- /AUTO:child-links -->
