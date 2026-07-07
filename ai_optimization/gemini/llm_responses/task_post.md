---
type: API Endpoint
title: Ai optimization - Gemini - Llm responses - Task post
description: Documentation for Ai optimization - Gemini - Llm responses - Task post
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_responses/task_post
tags: [ai_optimization, gemini, llm_responses, task_post]
timestamp: 2026-07-05T18:05:14.218Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint allows you to set asynchronous tasks to retrieve structured responses from specific Gemini LLM models using the Standard retrieval method. It is designed for non-real-time data delivery where tasks are processed based on system workload and completed within 72 hours.

### Important Parameters

* **`user_prompt`** (string) — **Required**. The question or prompt for the AI model. *Constraint: Maximum 500 characters.*
* **`model_name`** (string) — **Required**. The specific Gemini model and version (e.g., `gemini-2.5-flash`).
* **`max_output_tokens`** (integer) — Optional. Limits response length. *Constraints: Value must be between 1 and 4096 (default is 2048). If `use_reasoning` is true, the minimum value is 1024.*
* **`temperature`** (float) — Optional. Controls the randomness of the response. *Constraints: Value must be between 0 and 2 (default is 1.3).*
* **`top_p`** (float) — Optional. Controls token selection diversity. *Constraints: Value must be between 0 and 1 (default is 0.9).*
* **`system_message`** (string) — Optional. Instructions defining the AI's behavior, tone, or role. *Constraint: Maximum 500 characters.*
* **`message_chain`** (array) — Optional. Array of up to 10 conversation history objects containing `role` (`user` or `ai`) and `message` (max 500 characters) to maintain context.
* **`web_search`** (boolean) — Optional. Enables the AI model to access and cite real-time web search results. *Default: false.*
* **`use_reasoning`** (boolean) — Optional. Enables deep reasoning prior to response generation for supported models. *Default: false.*
* **`postback_url` / `pingback_url`** (string) — Optional. User-defined callback URLs to automatically receive results or status notifications once the task is completed.

### Constraints and Limits

* **Rate Limits:** Maximum of 2,000 API calls per minute, with a maximum of 100 tasks permitted per individual POST request.
* **Execution Time:** Tasks can take up to 72 hours to complete. If a task exceeds this limit, it is marked as failed and the fee is refunded.
* **Pricing & Billing:** Requires a $0.01 automatic prepayment per task. If the actual LLM cost is lower, the difference is refunded; tasks will not return results if the account balance is negative.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
