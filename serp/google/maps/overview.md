---
type: Concept
title: Serp - Google - Maps - Overview
description: Documentation for Serp - Google - Maps - Overview
resource: https://docs.dataforseo.com/v3/serp/google/maps/overview
tags: [serp, google, maps, overview]
timestamp: 2026-07-05T17:16:31.306Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API retrieves the top 100 search engine results from Google Maps based on a custom-defined location, search engine, and keyword. It emulates desktop (Windows, macOS) and mobile (iOS, Android) user agents while ignoring search history and personalization to deliver unbiased, accurate SERP coordinates and listings.

### Important Parameters
* **`keyword`** *(string, required)*: The search term or business query you want to run on Google Maps.
* **`location`** / **`search this area`** *(string/object, required)*: Specified location parameters used to emulate a custom Google Maps search area.
* **`device` / `os`** *(string, optional)*: Emulated device type (`desktop`, `mobile`) and operating system (`windows`, `macos`, `ios`, `android`).
* **`depth`** *(integer, optional)*: Number of results to retrieve (default is 100). Specifying a value above 100 (e.g., 150) increases the task cost multiplier.
* **`postback_url` / `pingback_url`** *(string, optional)*: Callback URLs used in the Standard method to receive notifications or payload results once tasks are completed.

### Constraints
* **Rate Limits**: A maximum of 2,000 combined POST and GET API calls per minute is permitted. 
* **Payload Size**: Each POST request is capped at a maximum of 100 tasks.
* **Billing Multiplier**: Setting the `depth` parameter above the default 100-result threshold incurs multiplier billing based on increments of 100 (e.g., a depth of 150 is billed as 2 tasks).

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
