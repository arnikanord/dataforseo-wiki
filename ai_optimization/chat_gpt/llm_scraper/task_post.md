---
type: API Endpoint
title: Ai optimization - Chat gpt - Llm scraper - Task post
description: Documentation for Ai optimization - Chat gpt - Llm scraper - Task post
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/task_post
tags: [ai_optimization, chat_gpt, llm_scraper, task_post]
timestamp: 2026-07-05T18:01:40.619Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### ChatGPT LLM Scraper API

The ChatGPT LLM Scraper API allows developers to programmatically submit search query tasks to ChatGPT and retrieve localized search results. It supports targeted geographical locations, languages, and optional real-time web search capabilities with citation extraction.

### Important Parameters

* **`keyword`** (string, Required): The search query to submit to ChatGPT; supports up to 2000 characters.
* **`location_name`** or **`location_code`** (string/integer, Required): Specifies the geographic location for the search (e.g., `United States` or `2840`).
* **`language_name`** or **`language_code`** (string, Required): Specifies the language of the search (e.g., `English` or `en`).
* **`force_web_search`** (boolean, Optional): Forces the AI model to browse and cite real-time web information.
* **`postback_url`** / **`pingback_url`** (string, Optional): Webhook URLs used to automatically deliver results or notifications once task execution completes.

### Constraints

* **Payload Limit**: A single POST request can contain a maximum of 100 tasks within the task array.
* **Rate Limit**: Users are restricted to a maximum of 2,000 API calls per minute.
* **Timeout Constraint**: Postback servers must respond within 10 seconds, or the connection will timeout and the task will be sent to the "Tasks Ready" queue.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
