---
type: API Endpoint
title: Business data - Trustpilot - Reviews - Task post
description: Documentation for Business data - Trustpilot - Reviews - Task post
resource: https://docs.dataforseo.com/v3/business_data/trustpilot/reviews/task_post
tags: [business_data, trustpilot, reviews, task_post]
timestamp: 2026-07-05T19:28:55.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [trustpilot overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Trustpilot Reviews Task Post API

This API endpoint allows you to programmatically set tasks to retrieve user reviews published on Trustpilot for a specific local business. By specifying a company's registered domain, you can collect and schedule review data delivery via active polling or webhooks.

---

### Important Parameters

#### Request Parameters (POST)

*   `domain` (string) — **Required**. The domain of the local establishment as it appears in the Trustpilot profile URL (e.g., `www.thepearlsource.com`).
*   `depth` (integer) — *Optional*. The number of reviews to return. The API bills per 20 results (1 SERP). Default: `20`. Max: `200`.
*   `sort_by` (string) — *Optional*. Sorting method for results. Values: `recency` (most recent first) or `relevance` (most relevant first). Default: `relevance`.
*   `priority` (integer) — *Optional*. Task processing speed priority. `1` for normal execution (default) and `2` for high priority (additional charges apply).
*   `postback_url` / `pingback_url` (string) — *Optional*. Callback URLs for receiving task notifications or compressed review payloads automatically upon task completion.

---

### Constraints

*   **Rate Limits:** You can send a maximum of 30 API calls per minute.
*   **Batch Size:** Each POST call can contain a maximum of 100 tasks within the array; requests exceeding this limit will return error `40006`.
*   **Billing Rule:** Accounts are metered and billed in increments of 20 reviews. Setting a parsing `depth` of 21, for example, will result in charges equivalent to 40 reviews.
*   **Server Timeout:** If using postback/pingback options, the receiving server must respond within 10 seconds, or the connection will time out and the task will revert to the "Tasks Ready" queue.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
