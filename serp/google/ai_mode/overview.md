---
type: Concept
title: Serp - Google - Ai mode - Overview
description: Documentation for Serp - Google - Ai mode - Overview
resource: https://docs.dataforseo.com/v3/serp/google/ai_mode/overview
tags: [serp, google, ai_mode, overview]
timestamp: 2026-07-05T17:14:41.027Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google AI Mode SERP API retrieves search engine results and raw HTML pages from Google's AI Mode feature based on specified keywords, languages, and locations. It supports real-time data delivery via the "Live" method, or more cost-effective asynchronous retrieval via the "Standard" method (using POST/GET, pingbacks, or postbacks).

### Key Parameters
* **`keyword`** *(string, required)*: The search query for which you want to retrieve Google AI Mode results.
* **`location_code` / `location_name`** *(string/integer, required)*: The specific geographical location to emulate for the search.
* **`language_code` / `language_name`** *(string, required)*: The language of the search results.
* **`device`** *(string, optional)*: The device type to emulate (e.g., desktop or mobile).
* **`depth`** *(integer, optional)*: The number of search results to retrieve (default values apply; higher depth increases API cost).
* **`postback_url` / `pingback_url`** *(string, optional)*: Callback URLs for automated result delivery or task completion notifications.

### Constraints
* **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute. 
* **Payload Limits**: Each POST request can contain a maximum of 100 individual tasks.
* **Billing Increments**: Accounts are billed for every 20 results returned for desktop searches, and every 10 results for mobile searches.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
