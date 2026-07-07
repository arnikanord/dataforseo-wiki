---
type: Concept
title: Ai optimization - Chat gpt - Llm responses - Overview
description: Documentation for Ai optimization - Chat gpt - Llm responses - Overview
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/overview
tags: [ai_optimization, chat_gpt, llm_responses, overview]
timestamp: 2026-07-05T17:59:46.318Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The ChatGPT LLM Responses API enables users to generate and retrieve structured responses from specific ChatGPT AI models based on custom input prompts. It supports real-time data retrieval via the Live method as well as asynchronous processing through the Standard method (utilizing POST/GET requests, postbacks, or pingbacks).

### Important Parameters
* **`model`** *(string, required)*: The specific ChatGPT AI model to use for the response generation (retrievable via the Models endpoint).
* **`prompt` / Input Parameters** *(string/object, required)*: The input query, brand, competitor, or target keyword details specified to generate the ChatGPT response.
* **`postback_url` / `pingback_url`** *(string, optional)*: User-specified endpoints used in the Standard method to receive task completion notifications or payload deliveries payload.

### Constraints
* **Rate Limits**: Maximum of 2,000 API calls per minute, with simultaneous Live requests capped at 30 per account.
* **Execution Timeouts**: Up to 120 seconds for the Live method and up to 72 hours for the Standard processing method.
* **Authentication**: Requires standard account credentials used as basic auth (API login and password) rather than token-based headers.

<!-- AUTO:child-links -->
## Pages in this section

- [live](live.md)
- [models](models.md)
- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:child-links -->
