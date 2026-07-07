---
type: Concept
title: Serp - Google - Dataset search - Overview
description: Documentation for Serp - Google - Dataset search - Overview
resource: https://docs.dataforseo.com/v3/serp/google/dataset_search/overview
tags: [serp, google, dataset_search, overview]
timestamp: 2026-07-05T17:28:31.320Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google Dataset Search API

### Description
The Google Dataset Search API retrieves top search engine results from the Google Dataset search engine based on specified keywords. It ignores personalized search factors and user history to deliver clean, objective data exclusively for desktop platforms.

### Important Parameters
* **`keyword`** *(string, required)*: The specific search term you want to retrieve dataset results for.
* **`device`** *(string, restriction)*: Must be set to `desktop` only.
* **`os`** *(string, optional)*: The operating system for which you want to simulate desktop results; accepted values are `Windows` or `macOS`.
* **`depth`** *(integer, optional)*: The number of results to retrieve (default is 20). Setting this value higher increases the billing cost proportionally (e.g., a depth of 30 is billed as 40).
* **`pingback_url` / `postback_url`** *(string, optional)*: Return URLs used in the Standard method to notify or automatically send results upon task completion.

### Constraints
* **Platform Limitation**: The API only supports `desktop` search results (no mobile simulator available).
* **Rate Limits**: You can make a maximum of 2,000 total POST and GET API calls per minute.
* **Bulk Limits**: Each POST call is limited to a maximum of 100 tasks.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
