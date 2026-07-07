---
type: Concept
title: Serp - Google - Events - Overview
description: Documentation for Serp - Google - Events - Overview
resource: https://docs.dataforseo.com/v3/serp/google/events/overview
tags: [serp, google, events, overview]
timestamp: 2026-07-05T17:21:01.204Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Events SERP API provides highly accurate, localized search engine results from Google Events Search based on a specified keyword and location. It emulates desktop search environments (Windows and macOS) in the English language, bypassing personalized search factors to deliver unbiased data.

### Important Parameters
* **`keyword`** *(string, required)*: The search term or query for which you want to retrieve Google Events data.
* **`location`** *(string/integer, required)*: The specific geographical location (e.g., city, country, or coordinates) to localize the search results.
* **`depth`** *(integer, optional)*: The number of results to retrieve (default is 10); setting this value higher increases the billing cost proportionally.
* **`os`** *(string, optional)*: The desktop operating system to emulate for the search; accepted values are `windows` or `macos`.
* **`postback_url` / `pingback_url`** *(string, optional)*: User-defined endpoints to receive automated notifications or raw payload results once a Standard task is processed.

### Constraints
* **Platform Limitation**: Supported for **desktop** devices only; mobile search emulation is not available.
* **Language Limitation**: The API works for the **English** language only.
* **Rate Limits**: Users can send up to **2,000 API calls per minute** in total (POST and GET combined), with each POST request containing a maximum of **100 tasks**.

<!-- AUTO:child-links -->
## Pages in this section

- [locations](locations.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
