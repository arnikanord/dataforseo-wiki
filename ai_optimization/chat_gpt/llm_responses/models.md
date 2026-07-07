---
type: Concept
title: Ai optimization - Chat gpt - Llm responses - Models
description: Documentation for Ai optimization - Chat gpt - Llm responses - Models
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/models
tags: [ai_optimization, chat_gpt, llm_responses, models]
timestamp: 2026-07-05T17:59:56.014Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a complete list of available ChatGPT Large Language Models (LLMs) supported by the system. It provides details on each model's capabilities, such as reasoning support, web search compatibility, and available data retrieval methods.

---

### Request Details
* **Endpoint:** `GET https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/models`
* **Headers:**
  * `Authorization`: Basic (base64 encoded credentials in format `login:password`)
  * `Content-Type`: `application/json`

---

### Key Response Parameters & Constraints

The API returns a JSON response containing a `tasks` array. Key fields within the `result` array of each task object include:

| Parameter | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `model_name` | String | Required | The unique name/identifier of the AI model. |
| `reasoning` | Boolean | Required | Indicates if the model supports deep reasoning capabilities. |
| `web_search_supported` | Boolean | Required | If `true`, the model can be used with the `web_search` parameter enabled. |
| `task_post_supported` | Boolean | Required | If `true`, the Standard (POST-GET) data retrieval method is available for this model. |
