---
type: Concept
title: Keywords data - Overview
description: Documentation for Keywords data - Overview
resource: https://docs.dataforseo.com/v3/keywords_data/overview
tags: [keywords_data, overview]
timestamp: 2026-07-05T18:09:11.517Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Keywords Data API provides comprehensive keyword analysis data extracted from Google Ads, Google Trends, and Bing search engines. It supports search volume, keyword discovery, and performance metrics via real-time (Live) or asynchronous (Standard) integration methods.

### Important Parameters
* **`location`** *(string, optional)*: The target location/geography for the search data (e.g., country, region, or city).
* **`language`** *(string, optional)*: The target language code for filtering the keyword results.
* **`postback_url` / `pingback_url`** *(string, optional)*: Custom callback URLs used in the Standard method to notify or deliver results once the task is complete.
* **`keywords`** *(array of strings, conditional)*: A batch list of up to 100 keywords to analyze for search volume or ad traffic metrics.

### Constraints
* **Rate Limits**: A maximum of 2,000 API calls per minute is allowed by default.
* **Content Restrictions**: Keywords related to prohibited categories under Google/Microsoft policies (e.g., weapons, tobacco, drugs, violence) will return no data.
* **Batch Failures**: If a single keyword within a batch (up to 100 keywords) violates the content policy, the API will fail to retrieve data for the entire batch.

<!-- AUTO:child-links -->
## Pages in this section

- [bing](bing/overview.md)
- [clickstream data](clickstream_data/overview.md)
- [dataforseo trends](dataforseo_trends/index.md)
- [google ads](google_ads/overview.md)
- [google trends](google_trends/overview.md)
<!-- /AUTO:child-links -->
