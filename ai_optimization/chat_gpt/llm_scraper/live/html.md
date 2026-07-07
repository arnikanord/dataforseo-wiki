---
type: Concept
title: Ai optimization - Chat gpt - Llm scraper - Live - Html
description: Documentation for Ai optimization - Chat gpt - Llm scraper - Live - Html
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/live/html
tags: [ai_optimization, chat_gpt, llm_scraper, live, html]
timestamp: 2026-07-05T18:02:51.120Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](../overview.md) · [ai optimization overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live ChatGPT LLM Scraper HTML API

The Live ChatGPT LLM Scraper HTML API provides the raw HTML source of ChatGPT search results based on a specified keyword, language, and geographic location. This live service is optimized for analyzing real-time AI-generated search page structures and output formats.

---

### Important Parameters

*   **`keyword`** (string) *Required*: The search query (up to 2000 characters). Special characters must be URL-encoded (e.g., "+" as `%2B`, "%" as `%25`).
*   **`location_name`** or **`location_code`** (string / integer) *Required*: The target geographic location. You must provide either the full location name (e.g., `United States`) or its corresponding location code (e.g., `2840`).
*   **`language_name`** or **`language_code`** (string) *Required*: The language of the search. You must provide either the full language name (e.g., `English`) or its code (e.g., `en`).
*   **`force_web_search`** (boolean) *Optional*: Forces the AI agent to access and cite real-time web information. Defaults to `false`.
*   **`expand_citations`** (boolean) *Optional*: Enables the retrieval of the expanded citation bar contents within the returned HTML. Defaults to `false` and requires `force_web_search` to be active.

---

### Constraints

*   **HTTP Method**: Requests must use the `POST` method with payload fields formatted in JSON (UTF-8 encoding).
*   **Rate Limits**: A maximum of 2,000 API calls per minute is permitted.
*   **Batch Operations**: Each individual Live LLM Scraper API call must contain exactly one task object in the payload array.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
