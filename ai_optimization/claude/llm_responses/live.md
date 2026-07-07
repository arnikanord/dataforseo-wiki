---
type: Concept
title: Ai optimization - Claude - Llm responses - Live
description: Documentation for Ai optimization - Claude - Llm responses - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/claude/llm_responses/live
tags: [ai_optimization, claude, llm_responses, live]
timestamp: 2026-07-05T18:04:30.521Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API allows users to retrieve structured responses from specific Claude LLM models, supporting features like real-time web search integration and reasoning capabilities. Results are delivered immediately via a synchronous POST endpoint inside a JSON-formatted tasks array.

### Important Parameters

* **`user_prompt`** (string, **Required**): The question or task for the AI model. Maximum **500 characters**.
* **`model_name`** (string, **Required**): The name and version of the Claude AI model (e.g., `claude-opus-4-0`).
* **`max_output_tokens`** (integer, Optional): Maximum tokens for the response. Ranges from `1` to `4096` (default is `2048`). Minimum is `1025` if `use_reasoning` is `true`.
* **`temperature`** / **`top_p`** (float, Optional): Controls response diversity and randomness (range `0` to `1`). *Cannot be configured together in the same request, and both are disabled if `use_reasoning` is `true`.*
* **`web_search`** (boolean, Optional): Enables the AI model to search, access, and cite current web information.
* **`use_reasoning`** (boolean, Optional): Instructs the model to perform a reasoning chain before outputting the final answer.

### Constraints

* **Rate Limits**: Maximum of 2,000 API calls per minute. 
* **Payload Limit**: Each API request is limited to exactly one task object in the POST array.
* **Concurrency**: Maximum of 30 concurrent Live LLM tasks per account.
* **Execution Timeout**: Task execution is guaranteed for up to 120 seconds.
* **Content Limits**: System messages and individual message chain roles are restricted to a maximum of 500 characters. The message chain array itself can contain up to 10 objects.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
