---
type: API Endpoint
title: Serp - Youtube - Organic - Task post
description: Documentation for Serp - Youtube - Organic - Task post
resource: https://docs.dataforseo.com/v3/serp/youtube/organic/task_post
tags: [serp, youtube, organic, task_post]
timestamp: 2026-07-05T17:45:00.642Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

The YouTube Organic API allows you to schedule tasks to retrieve the top 20 blocks of organic search engine results from YouTube, customized by specific location and language settings. Users can configure and submit up to 100 retrieval tasks per POST request to be processed under normal or high-priority execution speeds.

### Important Parameters & Constraints

*   **`keyword`** *(string, Required)*: The search term for the task. Maximum limit of **700 characters**. Must urlencode special characters (e.g., `%` to `%25` and `+` to `%2B`).
*   **`location_code`** or **`location_name`** *(integer/string, Required)*: Identifies the geographical location. You must specify either the numeric code (e.g., `2840`) or the full location name (e.g., `United States`).
*   **`language_code`** or **`language_name`** *(string, Required)*: Identifies the language of the search engine. You must specify either the code (e.g., `en`) or the full name (e.g., `English`).
*   **`postback_data`** *(string, Conditional)*: Required **only** if a `postback_url` is provided. The only accepted value is `advanced`.
*   **`block_depth`** *(integer, Optional)*: The number of parsed result blocks, defaulting to `20` with a maximum limit of `700`. Setting this above `20` may incur additional billing charges.
*   **Request Limits**: You can send up to **2,000 API calls per minute**, containing a maximum of **100 tasks per POST request**. Max payload volume violations will return error `40006`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
