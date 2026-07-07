---
type: Concept
title: Ai optimization - Overview
description: Documentation for Ai optimization - Overview
resource: https://docs.dataforseo.com/v3/ai_optimization/overview
tags: [ai_optimization, overview]
timestamp: 2026-07-05T17:56:51.018Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO AI Optimization API delivers real-time data for search optimization, keyword discovery, and LLM benchmarking. It provides structured insights from leading LLMs (including ChatGPT, Claude, Gemini, and Perplexity) through dedicated endpoints for responses, scraping, keyword search volume, and brand mentions.

### Important Parameters
* **`login` / `password`** *(Required)*: Your DataForSEO API account credentials used for authentication.
* **`pingback_url`** *(Optional)*: A callback URL where our system will send a notification once your tasks are completed.
* **`postback_url`** *(Optional)*: A callback URL where our system will automatically deliver the final results of your tasks upon completion.
* **Method selection (`Live` vs `Standard`)**: Dictates workflow; `Live` returns immediate synchronous results, while `Standard` requires distinct, asynchronous POST and GET calls.

### Constraints
* **Retrieval Methods**: The **AI Keyword Data API** and **LLM Mentions API** strictly support only the *Live* retrieval method, while the **LLM Responses** and **LLM Scraper** APIs support both *Standard* and *Live* methods.
* **Cost Variation**: Pricing is variable and depends directly on the selected retrieval method (Live vs. Standard), the priority of task execution, and the specific AI platform queried.

<!-- AUTO:child-links -->
## Pages in this section

- [ai keyword data](ai_keyword_data/overview.md)
- [chat gpt](chat_gpt/index.md)
- [claude](claude/index.md)
- [gemini](gemini/index.md)
- [llm mentions](llm_mentions/index.md)
- [perplexity](perplexity/index.md)
<!-- /AUTO:child-links -->
