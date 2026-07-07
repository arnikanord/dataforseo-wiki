---
type: Concept
title: Ai optimization - Perplexity - Llm responses - Live
description: Documentation for Ai optimization - Perplexity - Llm responses - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/perplexity/llm_responses/live
tags: [ai_optimization, perplexity, llm_responses, live]
timestamp: 2026-07-05T18:09:06.620Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Perplexity LLM Responses

The Live Perplexity LLM Responses endpoint allows you to retrieve real-time structured responses along with web search annotations from specific Perplexity AI models like the `sonar` family. It supports multi-turn conversations through formatted message chains, system instructions, and localized web searches.

#### Endpoint
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/ai_optimization/perplexity/llm_responses/live`

#### Key Parameters & Constraints

##### Required Parameters
* **`user_prompt`** (string): The query/task for the model. Max **500 characters**.
* **`model_name`** (string): The specific Perplexity model to use (e.g., `sonar`). 

##### Optional Parameters
* **`system_message`** (string): Defines the AI's role and behavior. Max **500 characters**.
* **`message_chain`** (array): Up to **10 objects** representing previous turns. Requires strict alternating `user` $\rightarrow$ `ai` order. Individual messages are limited to **500 characters**.
* **`max_output_tokens`** (integer): Range: `1` to `4096` (Default: `2048`).
* **`temperature`** (float): Range: `0` to `1.9` (Default: `0.77`).
* **`top_p`** (float): Range: `0` to `1` (Default: `0.9`).
* **`web_search_country_iso_code`** (string): Two-letter country ISO code for localizing search queries (sonar models only).

##### Resource Limits
* **Concurrent Requests:** Maximum of **30 concurrent tasks** per platform.
* **Rate Limits:** Up to **2000 API calls per minute**; each request must contain exactly 1 task.
* **Execution Timeout:** Up to **120 seconds**.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
<!-- /AUTO:sibling-links -->
