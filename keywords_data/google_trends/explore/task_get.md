---
type: Concept
title: Keywords data - Google trends - Explore - Task get
description: Documentation for Keywords data - Google trends - Explore - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/explore/task_get
tags: [keywords_data, google_trends, explore, task_get]
timestamp: 2026-07-05T18:24:50.634Z
---
<!-- AUTO:breadcrumbs -->
Up: [google trends overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves historical search trends data from Google Trends for a specific task using its unique identifier. This asynchronous system allows users to post a task and subsequently collect the structured JSON results—including trend graphs, maps, related queries, and topics—free of charge within a 30-day window.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/google_trends/explore/task_get/$id`

### Key Parameters & Constraints

| Parameter | Type | Position | Required | Description / Constraints |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | URL Path | Yes | The unique task identifier in **UUID** format. Must be retrieved within **30 days** of task creation. |
| `Authorization` | string | Header | Yes | Basic authentication credentials formatted as `"Basic <base64_encoded_credentials>"`. |
| `Content-Type` | string | Header | Yes | Must be set to `application/json`. |

### Important Response Fields
* **`status_code`**: General task readiness status (e.g., `20000` for success).
* **`items`**: Array of Google Trends components which can include:
  * `google_trends_graph`: Relative search interest over time formatted in ranges from `0` to `100`.
  * `google_trends_map`: Keyword popularity broken down by geographical region.
  * `google_trends_topics_list` & `google_trends_queries_list`: Top and rising related topics and search queries.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
