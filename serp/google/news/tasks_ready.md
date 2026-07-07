---
type: API Endpoint
title: Serp - Google - News - Tasks ready
description: Documentation for Serp - Google - News - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/news/tasks_ready
tags: [serp, google, news, tasks_ready]
timestamp: 2026-07-05T17:19:56.024Z
---
<!-- AUTO:breadcrumbs -->
Up: [news overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves a list of completed, unclaimed tasks for the selected Search Engine Results Page (SERP) search engine and type, specifically allowing you to collect task IDs for subsequent data retrieval. It is designed to be used in standard request queues where postbacks (webhooks) are not configured or have failed.

### Important Parameters

*   **Endpoint Path Variable (`$se`)**: Replace this variable in the URL `https://api.dataforseo.com/v3/serp/$se/tasks_ready` with the target search engine name (e.g., `google`).
*   **Search Engine Type (`se_type`)**: Identifies the search category returned in the results array (e.g., `news`).
*   **Tag (`tag`)**: An optional, user-defined task identifier returned in the response payload to help match returned IDs within your internal systems.

### Constraints & Rate Limits

*   **Rate Limit**: Users can make a maximum of **20 API calls per minute**.
*   **Capacity Limit**: Each API call returns up to **1,000 tasks** completed within the **three previous days**.
*   **Data Retention**: Tasks are omitted from the list if they have already been collected, or if they are not collected **within 3 days (72 hours)** of completion.
*   **Postback Limitation**: Tasks with a set `postback_url` will not appear on this list unless your server failed to receive the pingback (returning an HTTP status code outside of the `200`-`300` range).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
