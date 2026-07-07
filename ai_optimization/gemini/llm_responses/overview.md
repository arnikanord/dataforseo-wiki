---
type: Concept
title: Ai optimization - Gemini - Llm responses - Overview
description: Documentation for Ai optimization - Gemini - Llm responses - Overview
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_responses/overview
tags: [ai_optimization, gemini, llm_responses, overview]
timestamp: 2026-07-05T18:04:41.227Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Gemini LLM Responses API enables users to generate and retrieve structured responses from specific Gemini AI models based on custom input prompts. It is designed to help brands analyze how the AI responds to queries regarding their products, competitors, or target keywords.

### Important Parameters
* **`prompt` / Input Parameters**: The target keyword, brand, or query prompt submitted to the Gemini model.
* **`model`**: The specific Gemini AI model selected for generating the response (retrievable via the Gemini Models endpoint).
* **`pingback_url` / `postback_url`**: Optional callback URLs used in the Standard method to receive notifications or task results upon completion.

### Constraints
* **Rate Limits**: Maximum of 2,000 API calls per minute, with a simultaneous limit of 30 concurrent Live requests per account.
* **Execution Timeouts**: Tasks using the Live method time out after 120 seconds, while Standard tasks can take up to 72 hours to complete.

<!-- AUTO:child-links -->
## Pages in this section

- [live](live.md)
- [models](models.md)
- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:child-links -->
