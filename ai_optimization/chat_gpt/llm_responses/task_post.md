---
type: API Endpoint
title: Ai optimization - Chat gpt - Llm responses - Task post
description: Documentation for Ai optimization - Chat gpt - Llm responses - Task post
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/task_post
tags: [ai_optimization, chat_gpt, llm_responses, task_post]
timestamp: 2026-07-05T18:00:05.836Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

The ChatGPT LLM Responses endpoint allows you to asynchronously schedule tasks to retrieve structured AI responses from specific ChatGPT models. It is ideal for non-real-time data retrieval, supporting web search integration, custom system messages, and message history tracking.

### Important Parameters

- **`user_prompt`** (string, Required): The question or instructions for the AI model (maximum 500 characters).
- **`model_name`** (string, Required): The identifier of the target AI model and version (e.g., `gpt-4.1-mini`).
- **`max_output_tokens`** (integer, Optional): The token limit for the response (range: `16` or `1024` to `4096`; default: `2048`).
- **`temperature` / `top_p`** (float, Optional): Controls response randomness (`temperature` range: `0` to `2`) or diversity (`top_p` range: `0` to `1`). *Note: These parameters cannot be used together, and temperature is not supported in reasoning models.*
- **`web_search`** (boolean, Optional): Enables the AI model to search and cite live web information (default: `false`).
- **`system_message`** (string, Optional): Defines the AI's persona, tone, or behavioral instructions (maximum 500 characters).
- **`message_chain`** (array, Optional): An array of up to 10 historical conversation turns between the `user` and `ai`.

### Constraints

- **Payload Limits**: Supports up to 2,000 API calls per minute, with a maximum of 100 tasks per individual JSON POST request.
- **Execution Timeout**: Standard queue tasks can take up to 72 hours to complete before failing.
- **Financial Requirements**: Requires a minimum pre-authorization balance of $0.01 per task; tasks will not return results if the account balance remains negative upon task completion.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
