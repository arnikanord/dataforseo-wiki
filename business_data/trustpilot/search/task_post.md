---
type: API Endpoint
title: Business data - Trustpilot - Search - Task post
description: Documentation for Business data - Trustpilot - Search - Task post
resource: https://docs.dataforseo.com/v3/business_data/trustpilot/search/task_post
tags: [business_data, trustpilot, search, task_post]
timestamp: 2026-07-05T19:28:20.611Z
---
<!-- AUTO:breadcrumbs -->
Up: [trustpilot overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint allows you to submit search tasks to retrieve business profiles listed on the Trustpilot platform matching a specified keyword. You can retrieve results via a unique task ID, or configure pingbacks/postbacks for automated payload delivery upon completion.

### Important Parameters & Constraints

*   **`keyword`** (string, *Required*): The business category or company name search term. Maximum of 700 characters.
*   **`depth`** (integer, *Optional*): The number of search results to retrieve (default is `10`, maximum is `140`). Best provided in multiples of 20; accounts are charged per every 10 search results returned.
*   **`priority`** (integer, *Optional*): Task execution priority. Set to `1` for normal (default) or `2` for high priority (incurring additional charges).
*   **`postback_url` / `pingback_url`** (string, *Optional*): Callback URLs for receiving results or notifications upon task completion. 
*   **Rate Limits**: Supports up to 30 API calls per minute, with a maximum of 100 tasks contained within a single POST request.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
