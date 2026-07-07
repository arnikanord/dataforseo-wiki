---
type: API Endpoint
title: Ai optimization - Gemini - Llm responses - Tasks ready
description: Documentation for Ai optimization - Gemini - Llm responses - Tasks ready
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_responses/tasks_ready
tags: [ai_optimization, gemini, llm_responses, tasks_ready]
timestamp: 2026-07-05T18:05:25.618Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected task IDs for Gemini LLM responses initiated using the Standard method without a `postback_url`. Users can then query these specific task IDs using the "Task GET" endpoint to collect their final results.

### Key Constraints & Technical Limits
*   **Rate Limits:** Up to 20 API calls per minute.
*   **Data Retention:** Tasks remain on the list for up to three (3) days after completion; uncollected tasks are removed after this period.
*   **Pagination & Capacity:** Each API call returns up to 1,000 tasks completed within the previous three days.
*   **Billing & Postbacks:** No charges are incurred for calling this endpoint. Tasks are excluded from this list if a `postback_url` was specified, unless the postback request to your server failed (returning HTTP codes outside the `200-300` range).
*   **Account Balance:** Completed tasks will not be returned if the account balance is negative.

### Important Response Parameters
*   **`tasks_count`** (integer): The number of tasks returned in the `tasks` array.
*   **`id`** (string, UUID): The unique, system-wide task identifier.
*   **`endpoint`** (string): The dedicated URL path used to collect the final results for each target task.
*   **`se`** (string): The specific LLM model designated when the task was initially created.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
