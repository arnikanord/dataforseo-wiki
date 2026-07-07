---
type: API Endpoint
title: Ai optimization - Claude - Llm responses - Tasks ready
description: Documentation for Ai optimization - Claude - Llm responses - Tasks ready
resource: https://docs.dataforseo.com/v3/ai_optimization/claude/llm_responses/tasks_ready
tags: [ai_optimization, claude, llm_responses, tasks_ready]
timestamp: 2026-07-05T18:03:50.725Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint retrieves a list of completed, uncollected Claude LLM tasks that were submitted using the Standard method without a `postback_url`. It allows users to obtain task IDs and retrieval endpoints so they can collect the final results using a subsequent GET request.

### Crucial Constraints & Limits

*   **Rate Limits:** Up to **20 API calls per minute**.
*   **Capacity Limit:** Retrieve up to **1,000 tasks** per API call.
*   **Data Retention:** Tasks are only available on the list for **3 days (72 hours)** after completion; once collected, they are removed from the list. 
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the callback request to the user's server failed (returning an HTTP status code outside of the `200-300` range).
*   **Account Balance:** If the account balance is negative, completed task results cannot be retrieved.

### Key Output Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks.result.id` | string | Unique task identifier formatted as a [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier). |
| `tasks.result.endpoint` | string | The specific endpoint URL to be used to collect the results of the completed task. |
| `tasks.result.date_posted` | string | Date when the task was initially posted (UTC format). |
| `tasks.result.tag` | string | User-defined task identifier associated with the request. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
