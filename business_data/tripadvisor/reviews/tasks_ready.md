---
type: API Endpoint
title: Business data - Tripadvisor - Reviews - Tasks ready
description: Documentation for Business data - Tripadvisor - Reviews - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/reviews/tasks_ready
tags: [business_data, tripadvisor, reviews, tasks_ready]
timestamp: 2026-07-05T19:31:15.811Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Tripadvisor Reviews Completed Tasks API

The **Tasks Ready** endpoint retrieves a list of completed, uncollected Tripadvisor reviews tasks that did not use or failed to deliver via a `postback_url`. It allows users to obtain task UUIDs so they can subsequently fetch the finalized structured data using the corresponding results retrieval endpoint.

#### API Endpoints
*   **Tripadvisor Reviews Specific:** `GET https://api.dataforseo.com/v3/business_data/tripadvisor/reviews/tasks_ready`
*   **Dynamic Search Engine Variant:** `GET https://api.dataforseo.com/v3/business_data/$se/tasks_ready`
*   **Global Business Data Variant:** `GET https://api.dataforseo.com/v3/business_data/tasks_ready`

#### Constraints & Limits
*   **Rate Limit:** Up to 20 API calls per minute.
*   **Payload Limit:** Up to 1,000 tasks are returned per single API call.
*   **Data Retention:** Tasks remain on the list for a maximum of 3 days (72 hours) after completion or until they are collected.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the target postback server fails and returns an HTTP status code outside of the safe `200` to `300` range.
*   **Volume Recommendation:** For integrations demanding over 1,000 tasks per minute, pingbacks/postbacks should be used instead of this endpoint.

#### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks_count` | integer | Number of tasks packaged inside the active JSON response payload. |
| `tasks[].id` | string | Unique task identifier formatted as a UUID. |
| `tasks[].result[].id` | string | Unique identifier pointing to the actual query results ready for download. |
| `tasks[].result[].endpoint` | string | The dedicated URL path used to retrieve the underlying task results. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
