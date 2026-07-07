---
type: Concept
title: Ai optimization - Gemini - Llm responses - Live
description: Documentation for Ai optimization - Gemini - Llm responses - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_responses/live
tags: [ai_optimization, gemini, llm_responses, live]
timestamp: 2026-07-05T18:05:50.627Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Gemini LLM Responses API

This API endpoint allows you to retrieve real-time structured responses from specific Gemini AI models by passing custom prompts, model configurations, and conversation histories. It supports advanced features such as web search groundings and detailed sequential reasoning steps to output structured content alongside source annotations.

#### Endpoint
`POST https://api.dataforseo.com/v3/ai_optimization/gemini/llm_responses/live`

#### Constraints & Limitations
*   **Rate Limits:** Up to 2,000 API calls per minute; maximum of 30 concurrent live tasks per account.
*   **Execution Limit:** Task execution can take up to 120 seconds.
*   **Task Payload:** Each API call can contain only one task object.

#### Key Request Parameters

| Parameter | Type | Required | Range & Constraints | Description |
| :--- | :--- | :---: | :--- | :--- |
| `user_prompt` | string | **Yes** | Max 500 characters | The primary question or instructions for the AI model. |
| `model_name` | string | **Yes** | Valid Gemini identifier | Name and version (e.g., `gemini-2.5-flash`). Automatically falls back to the latest version if only the base name is provided. |
| `max_output_tokens`| integer | No | `1` to `4096` *(Default: 2048)* | Maximum tokens to generate. Minimum allowed is `1024` if `use_reasoning` is enabled. |
| `temperature` | float | No | `0.0` to `2.0` *(Default: 1.3)* | Controls response randomness (higher values are more diverse). |
| `top_p` | float | No | `0.0` to `1.0` *(Default: 0.9)* | Controls diversity of responses via nucleus sampling. |
| `web_search` | boolean | No | `true`, `false` *(Default: false)* | When enabled, allows the model to browse and cite real-time web results. |
| `system_message` | string | No | Max 500 characters | Define behavioral guidelines, tone, or roles for the model. |
| `message_chain` | array | No | Max 10 message objects | Preceding dialogue history. Objects must contain `role` (`user` or `ai`) and a `message` string (max 500 characters). |
| `use_reasoning` | boolean | No | `true`, `false` *(Default: false)* | Enables chain-of-thought logical processing before answering. Default for Gemini Pro models is automated. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
