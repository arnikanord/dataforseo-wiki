---
type: API Endpoint
title: Business data - Google - Questions and answers - Tasks ready
description: Documentation for Business data - Google - Questions and answers - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/google/questions_and_answers/tasks_ready
tags: [business_data, google, questions_and_answers, tasks_ready]
timestamp: 2026-07-05T19:27:30.816Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed Google My Business Questions and Answers tasks that have not yet been collected or returned via postback. Once identified, the task IDs can be used to retrieve the detailed task results using the corresponding GET endpoint.

---

### Endpoints
*   `GET https://api.dataforseo.com/v3/business_data/google/questions_and_answers/tasks_ready` (Specific to Google)
*   `GET https://api.dataforseo.com/v3/business_data/$se/tasks_ready` (Search engine specific)
*   `GET https://api.dataforseo.com/v3/business_data/tasks_ready` (All Business Data tasks)

---

### Constraints & Limits
*   **Rate Limit:** Up to **20 API calls per minute**.
*   **Capacity Limit:** Retrieves up to **1,000 tasks** completed within the previous **3 days** per API call.
*   **Retention Period:** Tasks are deleted from this list after **3 days** or once they are collected.
*   **Postback Exception:** Tasks successfully sent via `postback_url` will not appear in this list unless your server's response code was `< 200` or `> 300`.
*   **Volume Recommendation:** For integrations requiring over 1,000 tasks per minute, use pingbacks/postbacks instead of this endpoint due to processing delays.

---

### Important Parameters

#### Request Headers
*   `Authorization`: **String** *(Required)* – Basic Authentication credentials (`login:password` converted to Base64).
*   `Content-Type`: **String** *(Required)* – Must be set to `application/json`.

#### Response Fields (Output)
*   `tasks`: **Array** – Details of the response payload.
    *   `tasks.result`: **Array** – Contains metadata about the completed tasks.
        *   `id`: **String (UUID)** – The unique identifier of the completed task.
        *   `endpoint`: **String** – The specific URL path to request and collect the completed task's results.
        *   `tag`: **String** – User-defined string identifier passed when creating the task.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
