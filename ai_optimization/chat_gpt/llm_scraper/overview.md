---
type: Concept
title: Ai optimization - Chat gpt - Llm scraper - Overview
description: Documentation for Ai optimization - Chat gpt - Llm scraper - Overview
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/overview
tags: [ai_optimization, chat_gpt, llm_scraper, overview]
timestamp: 2026-07-05T18:00:51.326Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The ChatGPT LLM Scraper API retrieves structured results and raw HTML from ChatGPT Search mode based on a specified keyword and location. It helps businesses and developers understand how ChatGPT responds to search queries, as well as which sources, references, and brands it cites.

---

### Important Parameters

*   **`keyword`** *(string, Required)*: The search term or query you want ChatGPT to run.
*   **`location` / `location_code`** *(string/integer, Optional)*: The target geographical location for the search execution.
*   **`postback_url` / `pingback_url`** *(string, Optional)*: User-specified endpoints to receive notifications or payload delivery once asynchronous tasks are processed.

---

### Constraints

*   **Rate Limits**: A maximum of 2,000 API calls per minute is allowed (request limit increases are available upon request).
*   **Execution Timeout**: The Live endpoint has an execution execution time of up to 120 seconds.
*   **Authentication**: Requires API credentials (login and password) generated from the DataForSEO dashboard.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
