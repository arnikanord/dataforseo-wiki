---
type: API Endpoint
title: Ai optimization - Chat gpt - Llm responses - Tasks ready
description: Documentation for Ai optimization - Chat gpt - Llm responses - Tasks ready
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/tasks_ready
tags: [ai_optimization, chat_gpt, llm_responses, tasks_ready]
timestamp: 2026-07-05T18:00:21.232Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves a list of completed, uncollected ChatGPT LLM response tasks created using the Standard method without a `postback_url`. It allows users to obtain unique task IDs and matching collection endpoints, which can then be used to retrieve the final results.

---

### Important Parameters

The API response returns an array of tasks containing the following key fields:

*   **`id`** *(string, UUID)*: The unique identifier for each completed task.
*   **`endpoint`** *(string/URL)*: The specific URL endpoint required to collect the final results for each task.
*   **`se`** *(string)*: The LLM/Search Engine model specified when the task was initially created.
*   **`tag`** *(string)*: A user-defined identifier assigned to the task.

---

### Constraints and Limits

*   **Rate Limits:** Users are limited to a maximum of **20 API calls per minute**.
*   **Batch Limits:** Each API call returns up to **1,000 tasks** completed within the previous **3 days**.
*   **Data Retention:** Releasing results via this endpoint removes them from the list; uncollected tasks are automatically deleted after **3 days (72 hours)**.
*   **Postback Exclusion:** If a task was configured with a `postback_url`, it will not appear in this list unless your server failed to receive the postback (returning an HTTP code outside the `200–300` range).
*   **Account Balance:** Completed task results cannot be retrieved if your account balance is negative.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
