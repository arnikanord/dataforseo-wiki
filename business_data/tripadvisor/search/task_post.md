---
type: API Endpoint
title: Business data - Tripadvisor - Search - Task post
description: Documentation for Business data - Tripadvisor - Search - Task post
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/search/task_post
tags: [business_data, tripadvisor, search, task_post]
timestamp: 2026-07-05T19:30:14.815Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to set tasks for retrieving a list of business profiles from Tripadvisor based on a specified keyword and location. The system executes these tasks asynchronously, delivering results through a companion retrieval endpoint, pingbacks, or postbacks.

### HTTP Request
`POST https://api.dataforseo.com/v3/business_data/tripadvisor/search/task_post`

### Important Parameters

| Parameter | Type | Required / Optional | Constraints & Description |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Required** | The business category, company name, or prominent place (max 700 characters). |
| `location_name` | string | **Required** (if no `location_code`) | Full name of the target location (e.g., `London,England,United Kingdom`). |
| `location_code` | integer | **Required** (if no `location_name`) | Unique location identifier code (e.g., `1003854`). |
| `depth` | integer | Optional | Number of results to return (default: `30`, max: `210`). Strongly recommended to use multiples of 30. |
| `priority` | integer | Optional | Task execution priority: `1` (normal, default) or `2` (high, incurs extra charge). |
| `postback_url` | string | Optional | URL where gzipped task results will be sent upon completion. |
| `pingback_url` | string | Optional | GET notification URL triggered when the task is completed. |

### Constraints & Limitations
- **Rate Limit**: Maximum of 2,000 API calls per minute.
- **Batch Size**: Each POST call must contain no more than 100 tasks; exceeding this triggers error `40006`.
- **Billing**: Accounts are billed per segment of 30 search results (e.g., setting a `depth` of 31 is charged as 60 results).
- **Timeout**: Callback servers must respond to pingbacks/postbacks within 10 seconds to prevent connection aborts.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
