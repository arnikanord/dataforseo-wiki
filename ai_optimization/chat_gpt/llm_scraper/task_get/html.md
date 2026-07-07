---
type: Concept
title: Ai optimization - Chat gpt - Llm scraper - Task get - Html
description: Documentation for Ai optimization - Chat gpt - Llm scraper - Task get - Html
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/task_get/html
tags: [ai_optimization, chat_gpt, llm_scraper, task_get, html]
timestamp: 2026-07-05T18:02:16.120Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](../overview.md) · [ai optimization overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the extracted HTML content for a specific ChatGPT LLM scraper task. Users can fetch results free of charge within 7 days of posting the initial scraping task.

### Endpoint
`GET https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/task_get/html/$id`

### Key Parameters

*   **`id`** *(string, Required)*: The unique task identifier in UUID format, passed directly as a path parameter. 

### Constraints and Specifications

*   **Task Retention**: Task results can only be retrieved within **7 days** of creation.
*   **Authentication**: Requires Basic Authentication using your DataForSEO API credential keys.
*   **Format**: The `id` must be a valid UUID sequence (e.g., `02261816-2027-0066-0000-c27d02864073`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
