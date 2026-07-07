---
type: API Endpoint
title: Serp - Baidu - Organic - Task post
description: Documentation for Serp - Baidu - Organic - Task post
resource: https://docs.dataforseo.com/v3/serp/baidu/organic/task_post
tags: [serp, baidu, organic, task_post]
timestamp: 2026-07-05T17:49:30.531Z
---
<!-- AUTO:breadcrumbs -->
Up: [baidu overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Baidu Organic SERP Tasks API

The Baidu Organic SERP Tasks API allows users to programmatically submit search engine result retrieval tasks targeting the top Baidu SERP results for specific keywords and locations. It supports customized location, language, and device configurations, executing searches iteratively with multiple priority options.

---

### Important Parameters

#### Request Parameters
*   `keyword` *(string, Required)*: The target search term up to 700 characters. Special characters like `%` and `+` must be URL-encoded (as `%25` and `%2B` respectively).
*   `language_name` / `language_code` *(string, Required)*: The search language. Baidu officially supports Simplified Chinese (`Chinese (Simplified)` or `zh_CN`). You must provide one of these parameters.
*   `location_name` / `location_code` / `location_coordinate` *(string/integer, Required)*: Target location identifier. One of these three fields must be used to set the geographic location.
*   `priority` *(integer, Optional)*: Task execution priority. Set to `1` for normal execution (default) or `2` for high-speed execution (costs extra).
*   `depth` *(integer, Optional)*: The maximum number of parsed results to scrape. Defaults to `10`; maximum allowed value is `700`.
*   `get_website_url` *(boolean, Optional)*: If set to `true`, the system crawls and returns the resolved, direct website URL instead of Baidu's encoded redirect links. **Note: This multiplies the task cost by 10.**
*   `postback_url` / `pingback_url` *(string, Optional)*: Callback endpoints for automated task status and result notifications.

---

### Key Constraints and Limits

*   **Payload Size:** Each request supports a maximum of 100 task objects.
*   **Rate Limits:** Up to 2,000 API calls can be sent per minute. Any payload exceeding the 100-task limit will return the `40006` error. 
*   **Web Hook Timeout:** Callback connections to the user-set `postback_url` or `pingback_url` will timeout and fail if the target server does not respond within 10 seconds.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
