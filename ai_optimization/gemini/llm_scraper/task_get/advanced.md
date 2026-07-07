---
type: Concept
title: Ai optimization - Gemini - Llm scraper - Task get - Advanced
description: Documentation for Ai optimization - Gemini - Llm scraper - Task get - Advanced
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/task_get/advanced
tags: [ai_optimization, gemini, llm_scraper, task_get, advanced]
timestamp: 2026-07-05T18:07:31.405Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](../overview.md) · [ai optimization overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the results of an advanced Gemini LLM Scraper task using its unique system identifier. The response contains formatted markdown content, referenced sources, and detailed search engine result page (SERP) elements such as text, tables, and images.

### Endpoint
`GET https://api.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/task_get/advanced/$id`

### Key Parameters & Constraints

#### Path Parameters
*   **`id`** (string, Required): The unique task identifier (UUID) generated when the task was created.

#### Key Response Fields
*   **`tasks.status_code`** (integer): Indicates the status of the specific task (successful results are typically indicated by `20000`).
*   **`tasks.result.markdown`** (string): The primary scraped result formatted in Markdown.
*   **`tasks.result.sources`** (array): Websites and resources cited or referenced by the model.
*   **`tasks.result.items`** (array): Individual parsed elements extracted from the output, categorized by `item_types` (`gemini_text`, `gemini_table`, `gemini_images`).

### Constraints & Rules
*   **Data Retention:** Task results are stored and can be requested for free within **30 days** after posting the task.
*   **Billing:** Your account is only charged for posting a task; retrieving the results from this endpoint does not incur additional costs.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
