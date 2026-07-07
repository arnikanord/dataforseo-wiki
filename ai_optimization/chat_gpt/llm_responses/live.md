---
type: Concept
title: Ai optimization - Chat gpt - Llm responses - Live
description: Documentation for Ai optimization - Chat gpt - Llm responses - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/live
tags: [ai_optimization, chat_gpt, llm_responses, live]
timestamp: 2026-07-05T18:00:45.427Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

The Live ChatGPT LLM Responses endpoint allows you to retrieve structured, real-time responses from specific ChatGPT AI models using a synchronous POST request. It supports advanced features such as web search integration, location-scoped searching, and custom conversational message chains.

### **Endpoint**
`POST https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/live`

### **Most Important Parameters**

#### **Required Parameters**
*   **`user_prompt`** *(string)*: The query or instruction for the AI. Character limit: **up to 500 characters**.
*   **`model_name`** *(string)*: The targeted LLM (e.g., `gpt-4o`, `gpt-4.1-mini`). Refer to the Models endpoint to fetch currently available models.

#### **Optional Parameters & Constraints**
*   **`system_message`** *(string)*: Instructions structuring the AI's persona, tone, or constraints. Limit: **up to 500 characters**.
*   **`message_chain`** *(array)*: Up to **10 conversational message objects** containing `role` (`user` or `ai`) and `message` (up to 500 characters each) to manage context.
*   **`max_output_tokens`** *(integer)*: Maximum tokens to generate (min `16` for non-reasoning, `1024` for reasoning models; max `4096`; default `2048`).
*   **`temperature`** *(float)* / **`top_p`** *(float)*: Controls response creativity. **Note:** Cannot be used together in the same request, and neither is supported in reasoning models.
*   **`web_search`** *(boolean)*: Enables real-time web browsing to source up-to-date online information (default: `false`).
*   **`web_search_country_iso_code`** *(string)* / **`web_search_city`** *(string)*: Geolocates web search parameters. **Note:** Not supported for the `o3-mini`, `o1-pro`, and `o1` models.

### **System Constraints**
*   **Rate Limits:** Maximum of **2000 API calls per minute**; limited to **only 1 task per call**.
*   **Concurrency:** Maximum of **30 concurrent Live tasks** per account.
*   **Execution Timeout:** Maximum task execution duration is **120 seconds**.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
