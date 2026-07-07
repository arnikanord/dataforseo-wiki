---
type: API Endpoint
title: Ai optimization - Claude - Llm responses - Task post
description: Documentation for Ai optimization - Claude - Llm responses - Task post
resource: https://docs.dataforseo.com/v3/ai_optimization/claude/llm_responses/task_post
tags: [ai_optimization, claude, llm_responses, task_post]
timestamp: 2026-07-05T18:03:30.721Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to asynchronously schedule tasks to retrieve structured AI responses from specific Claude LLM models. It serves as the standard, non-real-time data retrieval method, processing requests asynchronously within a window of up to 72 hours.

---

### Important Parameters

#### Required Parameters
*   `user_prompt` *(string)*: The core question or prompt sent to the Claude model. **Constraint:** Maximum of 500 characters.
*   `model_name` *(string)*: The target AI model name and version (e.g., `claude-sonnet-4-0`).

#### Key Optional Parameters
*   `max_output_tokens` *(integer)*: Maximum limit of tokens generated in the response. **Constraints:** Default is `2048`, range is `1` to `4096` (Minimum is `1025` if `use_reasoning` is enabled).
*   `temperature` *(float)*: Controls the randomness of the response. **Constraints:** Value between `0` and `1` (Default: `0.7`). Cannot be used together with `top_p` or when `use_reasoning` is `true`.
*   `top_p` *(float)*: Controls output diversity. **Constraints:** Value between `0` and `1`. Cannot be used together with `temperature` or when `use_reasoning` is `true`.
*   `web_search` *(boolean)*: Enables real-time web browsing and citations. **Constraint:** Default is `false`.
*   `use_reasoning` *(boolean)*: Enables internal reasoning steps before generating the final response. **Constraints:** Default is `false`. If `true`, `force_web_search` must be `false`, and `temperature`/`top_p` parameters cannot be specified.
*   `system_message` *(string)*: Instructions detailing the AI's role or behavior. **Constraint:** Maximum of 500 characters.
*   `message_chain` *(array)*: Up to 10 previous conversation turns to maintain context, structured as objects containing `role` (`user` or `ai`) and `message` (up to 500 characters).
*   `postback_url` / `pingback_url` *(string)*: URLs for receiving notifications or gzipped payloads immediately upon task completion.

---

### Key Constraints and Rules
*   **Rate Limits:** Users can send up to 2,000 API calls per minute. Each POST call can contain a maximum of 100 tasks; exceeding this triggers a `40006` error.
*   **Financials:** Requires a $0.01 automatic prepayment per task. The actual cost differences are refunded to the account balance, but unfinished tasks exceeding 72 hours are aborted and refunded entirely.
*   **Balance Thresholds:** If an account balance falls negative, results will not be delivered even if the task is finished successfully.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
