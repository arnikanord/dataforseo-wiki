---
type: Concept
title: Serp - Google - Jobs - Overview
description: Documentation for Serp - Google - Jobs - Overview
resource: https://docs.dataforseo.com/v3/serp/google/jobs/overview
tags: [serp, google, jobs, overview]
timestamp: 2026-07-05T17:25:41.345Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

The Google Jobs API retrieves structured search results or raw HTML pages from the Google Jobs search engine based on specific keywords, locations, and languages. It emulates precise geolocation while ignoring personalized search factors like user history to deliver highly accurate, unbiased job listings.

### Important Parameters

* **`keyword`** (string, required): The search query or job title you want to retrieve listings for.
* **`location`** (string/integer, optional): The target location for the search; can be specified as a name or a unique location code.
* **`language`** (string, optional): The language code for the search results (e.g., `en`, `es`).
* **`depth`** (integer, optional): The number of search results to retrieve; setting this above the default value (typically 10) increases the task cost proportionally.
* **`postback_url`** / **`pingback_url`** (string, optional): Webhook URLs used to receive notifications or the payload automatically once results are ready.

### Constraints

* **Rate Limits**: Users can make a maximum of 2,000 total POST and GET API calls per minute, with a limit of 100 tasks per individual POST request.
* **Result Limit**: The Advanced function supports retrieving a maximum of 200 search results per task.
* **Cost Mechanics**: Task pricing scales with priority (Normal vs. High) and the specified `depth` parameter (e.g., retrieving 15 results is billed as 20 if the default increment is 10).

<!-- AUTO:child-links -->
## Pages in this section

- [locations](locations.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
