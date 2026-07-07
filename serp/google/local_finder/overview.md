---
type: Concept
title: Serp - Google - Local finder - Overview
description: Documentation for Serp - Google - Local finder - Overview
resource: https://docs.dataforseo.com/v3/serp/google/local_finder/overview
tags: [serp, google, local_finder, overview]
timestamp: 2026-07-05T17:17:31.315Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Local Finder SERP API retrieves top search engine results for a specified keyword, location, and search engine, designed to emulate real-time search parameters with high accuracy. It supports both Live (real-time) and Standard (post/get queue) delivery methods across desktop and mobile device configurations.

### Important Parameters
* **`keyword`** *(string, required)*: The search term for which you want to retrieve Google Local Finder results.
* **`location` / `search_engine`** *(string, required)*: Parameters used to specify the geographic location and the search engine domain to ensure accurate localized results.
* **`device` / `os`** *(string, optional)*: Specifies the device type (`desktop`, `mobile`) and operating system (`Windows`, `macOS`, `iOS`, `Android`) for the search emulation.
* **`depth`** *(integer, optional)*: Determines the number of results to retrieve; increasing this value past the default increases cost.
* **`postback_url` / `pingback_url`** *(string, optional)*: Callback URLs used in the Standard method to notify or deliver results once the task is complete.

### Constraints
* **Rate Limits**: A maximum database limit of 2,000 combined POST and GET API calls per minute is enforced.
* **Payload Limits**: Each POST request must contain no more than 100 individual tasks.
* **Billing Increments**: Results are billed in increments of every 20 results for desktop searches and every 10 results for mobile searches when `depth` is increased.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
