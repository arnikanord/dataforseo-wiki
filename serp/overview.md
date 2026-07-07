---
type: Concept
title: Serp - Overview
description: Documentation for Serp - Overview
resource: https://docs.dataforseo.com/v3/serp/overview
tags: [serp, overview]
timestamp: 2026-07-05T17:10:21.617Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO SERP API delivers accurate, localized search engine results from major platforms like Google, Bing, Yahoo, and Baidu. It supports real-time data retrieval via the Live method, as well as cost-effective asynchronous processing via the Standard method (postback/pingback).

### Important Parameters
* **`keyword`** *(string, Required)*: The search term for which you want to retrieve SERP results.
* **`location` / `language`** *(string, Required)*: Parameters used to emulate highly accurate, localized search environments.
* **`device` / `os`** *(string, Optional)*: Specifies the simulated device type (`mobile`, `desktop`) and operating system (`iOS`, `Android`, `Windows`, `macOS`).
* **`depth`** *(integer, Optional)*: The number of search results to retrieve (higher values increase the task cost).
* **`pingback_url` / `postback_url`** *(string, Optional)*: Callback URLs used in the Standard method to receive notifications or final payloads automatically. 

### Constraints
* **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute, with each POST payload limited to a maximum of 100 tasks.
* **Device Restrictions**: Google News, Events, Images, Search By Image, and Jobs are currently restricted to `desktop` only.
* **Cost Multipliers**: Setting the `depth` parameter above search-engine-specific default limits (typically 10) will incur extra billing per result block.

<!-- AUTO:child-links -->
## Pages in this section

- [ai summary](ai_summary.md)
- [screenshot](screenshot.md)
- [baidu](baidu/overview.md)
- [bing](bing/overview.md)
- [google](google/overview.md)
- [naver](naver/overview.md)
- [seznam](seznam/overview.md)
- [yahoo](yahoo/overview.md)
- [youtube](youtube/overview.md)
<!-- /AUTO:child-links -->
