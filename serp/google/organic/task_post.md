---
type: API Endpoint
title: Serp - Google - Organic - Task post
description: Documentation for Serp - Google - Organic - Task post
resource: https://docs.dataforseo.com/v3/serp/google/organic/task_post
tags: [serp, google, organic, task_post]
timestamp: 2026-07-05T17:12:26.019Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Organic SERP API allows users to programmatically set search engine result page (SERP) scraping tasks for specific keywords, locations, and languages. It supports both POST requests to establish scraping tasks and automated webhook mechanisms (pingbacks/postbacks) to deliver the results once execution is completed.

---

### Important Constraints
* **Rate Limits:** You can send up to 2,000 API requests per minute, with each POST request limited to a maximum of 100 individual tasks.
* **Payload Restrictions:** The maximum length for the `keyword` field is 700 characters.
* **Server Timeouts:** If utilizing `postback_url` or `pingback_url`, your server must respond within 10 seconds; otherwise, the connection is aborted, and the task is moved to the "Tasks Ready" list.
* **Pricing Multipliers:** Specific search operator parameters (such as `site:`, `link:`, `filetype:`, etc.) in the `keyword` field will multiply the billing charge per task by 5.

---

### Key Parameters

#### Required Parameters (Conditional)
* **`keyword`** *(string)*: The search term query. Required unless a direct Google query `url` is provided.
* **`location_code`** *(integer)* / **`location_name`** *(string)* / **`location_coordinate`** *(string)*: Identifies the geographic search location. At least one of these parameters must be specified.
* **`language_code`** *(string)* / **`language_name`** *(string)*: Identifies the search engine language. At least one of these parameters must be specified.
* **`postback_data`** *(string)*: Must be configured (`regular`, `advanced`, or `html`) if a `postback_url` is defined.

#### Key Optional Parameters
* **`depth`** *(integer)*: Maximum number of search results retrieved (default: `10`, max: `700`).
* **`device`** *(string)*: Target device for SERP generation (`desktop` or `mobile`).
* **`priority`** *(integer)*: Execution priority where `1` represents normal and `2` represents high execution speed (additional charges apply).
* **`postback_url` / `pingback_url`** *(string)*: Webhook URLs used to receive raw data packages or notifications when tasks finish execution. 
* **`stop_crawl_on_match`** *(array)*: Stop crawling successive result pages once specified domains or wildcard matches are reached.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [live · regular](live/regular.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
