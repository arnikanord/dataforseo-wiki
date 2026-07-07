---
type: API Endpoint
title: Business data - Google - Hotel searches - Tasks ready
description: Documentation for Business data - Google - Hotel searches - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_searches/tasks_ready
tags: [business_data, google, hotel_searches, tasks_ready]
timestamp: 2026-07-05T19:22:50.614Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected tasks for Google Hotel Searches to help developers gather results when not using a `postback_url`. It provides the unique task identifiers (`id`) which can then be used to retrieve the payload via the Task GET endpoint.

---

### Important Parameters

| Parameter | Type | Location | Presence | Description |
| :--- | :--- | :--- | :--- | :--- |
| `$se` | string | URL Path | Optional | Specifies the search engine name (e.g., `google`). |

---

### Constraints & Limitations

*   **Rate Limits:** Users are restricted to a maximum of **20 API calls per minute**.
*   **Data Retention:** Tasks reside on the list for only **three days (72 hours)** after completion or until they are successfully collected.
*   **Result Limits:** Each API call returns up to **1,000 completed tasks** at a time.
*   **Postback Restriction:** Setting a `postback_url` removes tasks from this endpoint unless the postback request fails with a status code outside the `200–300` range.
*   **Volume Recommendation:** For workloads exceeding 1,000 tasks per minute, using webhooks/postbacks is recommended over polling this endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
