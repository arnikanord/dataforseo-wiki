---
type: Concept
title: Ai optimization - Perplexity - Llm responses - Overview
description: Documentation for Ai optimization - Perplexity - Llm responses - Overview
resource: https://docs.dataforseo.com/v3/ai_optimization/perplexity/llm_responses/overview
tags: [ai_optimization, perplexity, llm_responses, overview]
timestamp: 2026-07-05T18:08:31.712Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Perplexity LLM Responses API generates and retrieves instant, structured AI responses using specified Perplexity models and input keywords. Designed to help analyze how the LLM perceives brands, products, or competitors, the API operates solely via a synchronous Live retrieval method.

---

### Important Parameters
* **Model (Implicit/Endpoint Dependent)**: Must be selected from the list of available Perplexity AI models retrieved via the LLM Responses Models endpoint.
* **Prompt/Query (Implicit Input)**: The target keywords, topics, or brand queries specified in your request payload to generate the AI response.

---

### Constraints
* **Rate Limits**: Maximum of 2,000 API calls per minute.
* **Concurrency Limit**: Maximum of 30 simultaneous (concurrent) requests.
* **Execution Timeout**: Task execution time can take up to 120 seconds.
* **Retrieval Method**: Supports only the Live retrieval method (no asynchronous POST/GET separation).

<!-- AUTO:child-links -->
## Pages in this section

- [live](live.md)
- [models](models.md)
<!-- /AUTO:child-links -->
