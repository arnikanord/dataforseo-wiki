---
type: API Endpoint
title: Keywords data - Google trends - Explore - Task post
description: Documentation for Keywords data - Google trends - Explore - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/explore/task_post
tags: [keywords_data, google_trends, explore, task_post]
timestamp: 2026-07-05T18:24:15.138Z
---
<!-- AUTO:breadcrumbs -->
Up: [google trends overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This queue-based endpoint allows you to set tasks to retrieve keyword popularity and search trends data from the "Explore" feature of Google Trends. You can analyze search interest across multiple platforms, including Google Search (web), Google News, YouTube, Google Images, and Google Shopping.

### Important Parameters

* **`keywords`** *(array, Required)*: A list of search terms (maximum 5 keywords per array, up to 100 characters per keyword). Special characters like `< > | \ " - + = ~ ! : * ( ) [ ] { }` are forbidden.
* **`location_name` / `location_code`** *(string / integer, Optional)*: The geographic scope for search results; defaults to global. Specify either name (e.g., `United Kingdom`) or numeric code (e.g., `2840`).
* **`type`** *(string, Optional)*: The Google Trends platform target. Possible values: `web` (default), `news`, `youtube`, `images`, or `froogle` (Google Shopping).
* **`date_from` / `date_to`** *(string, Optional)*: Custom timeframe formatted as `"yyyy-mm-dd"`. Historical data limit is `2004-01-01` for `web` search and `2008-01-01` for all other search types.
* **`time_range`** *(string, Optional)*: Pre-configured search time range presets (e.g., `past_hour`, `past_7_days`, `past_12_months`, `past_5_years`). Ignored if `date_from` or `date_to` are declared.
* **`item_types`** *(array, Optional)*: Types of visual and query data elements to retrieve. Values include: `"google_trends_graph"` (default), `"google_trends_map"`, `"google_trends_topics_list"`, and `"google_trends_queries_list"`.
* **`postback_url` / `pingback_url`** *(string, Optional)*: Recipient server callbacks to receive results automatically as a compressed `gzip` payload or receive a completed task notification status.

### Constraints

* **Rate Limits**: Users are restricted to a total of 500k daily requests across all Google Trends endpoints. You can send up to 2,000 API calls per minute, with a maximum payload of 100 tasks per single POST request.
* **Keyword Limitations**: To receive `"google_trends_topics_list"` and `"google_trends_queries_list"`, you must specify a maximum of 1 keyword in the search array. 
* **Callback Timeout**: If your server fails to respond to a callback payload within 10 seconds, the connection returns a timeout error and the task is moved to the manual pull queue (`tasks_ready`).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
