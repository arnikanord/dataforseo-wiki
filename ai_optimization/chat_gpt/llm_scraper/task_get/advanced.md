---
type: Concept
title: Ai optimization - Chat gpt - Llm scraper - Task get - Advanced
description: Documentation for Ai optimization - Chat gpt - Llm scraper - Task get - Advanced
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/task_get/advanced
tags: [ai_optimization, chat_gpt, llm_scraper, task_get, advanced]
timestamp: 2026-07-05T18:02:06.520Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](../overview.md) · [ai optimization overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the results of an advanced ChatGPT LLM Scraper task using the unique system identifier generated during task creation. It returns detailed model-derived outputs, including search results, brand entities, relevant URLs, scraped markdown content, and source references.

### Important Parameters & Constraints

*   **`id`** *(string, Required)*: A unique task identifier in [UUID format](https://en.wikipedia.org/wiki/Universally_unique_identifier) passed in the URL path.
*   **Method**: `GET`
*   **Endpoint**: `https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/task_get/advanced/$id`
*   **Time Limit Constraint**: Task results are held and can be requested for free within **30 days** after initiating the task. 
*   **Authentication**: Requires HTTP Basic Authentication using credentials from the user's dashboard.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
