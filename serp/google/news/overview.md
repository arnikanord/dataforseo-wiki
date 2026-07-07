---
type: Concept
title: Serp - Google - News - Overview
description: Documentation for Serp - Google - News - Overview
resource: https://docs.dataforseo.com/v3/serp/google/news/overview
tags: [serp, google, news, overview]
timestamp: 2026-07-05T17:19:21.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google News SERP API delivers the top 100 search results from the "News" tab in Google vertical search based on a specific keyword, location, and search engine. It bypasses user personalization factors to emulate unbiased desktop search results for Windows or macOS environments.

### Important Parameters
* **`keyword`** *(string, required)*: The specific search query to retrieve Google News SERP data for.
* **`location` / `search_engine`** *(string, required)*: Parameters used to target and emulate precise geographical and search engine environments.
* **`depth`** *(integer, optional)*: Specifies the number of results to retrieve (default is 100); setting this above the default increment increases task costs.
* **`pingback_url` / `postback_url`** *(string, optional)*: Delivery endpoints used in the Standard method to receive status notifications or payload results automatically.
* **`os`** *(string, optional)*: Desktop operating system to emulate; restricted to `Windows` or `macOS`.

### Constraints
* **Platform Limitation**: Results are restricted to `desktop` clients only (mobile is not supported).
* **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute; individual POST payload sizes are limited to a maximum of 100 tasks.
* **Billing Multipliers**: Cost calculation is based on result volume; setting `depth` above 100 multiplies the cost for every additional block of 100 results (e.g., a depth of 150 counts as two tasks).

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
