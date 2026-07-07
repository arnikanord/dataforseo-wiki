---
type: API Endpoint
title: Business data - Google - Reviews - Tasks ready
description: Documentation for Business data - Google - Reviews - Tasks ready
resource: https://docs.dataforseo.com/v3/business_data/google/reviews/tasks_ready
tags: [business_data, google, reviews, tasks_ready]
timestamp: 2026-07-05T19:25:55.815Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** endpoint provides a list of completed, uncollected Google Reviews tasks which can subsequently be gathered using the `Task GET` endpoint. It acts as an alternative workflow for retrieving completed task IDs when a `postback_url` is not utilized or if a postback delivery fails.

---

### Important Parameters

| Parameter | Type | Required/Optional | Description |
| :--- | :--- | :--- | :--- |
| **`$se`** | Path Variable | Optional | Specifies the search engine name within the endpoint trajectory (e.g., `google`). |
| **`Authorization`** | Header | Required | Basic authentication credentials (format: `Basic login:password` encoded in Base64). |

---

### Constraints and Specifications

* **Rate Limit:** Up to **20 API calls per minute**.
* **Data Volume:** Returns a maximum of **1,000 tasks** per API call.
* **Expiration:** Only returns tasks completed within the **previous 3 days**; collected tasks are purged from this list.
* **Architecture Limitation:** High-volume integrations needing to collect more than 1,000 tasks per minute should use **pingbacks/postbacks** instead of this endpoint due to polling delays.
* **Postback Exclusions:** If a `postback_url` is successfully used, tasks will not appear in this list unless your server's response code falls outside the `200` to `300` HTTP range.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
