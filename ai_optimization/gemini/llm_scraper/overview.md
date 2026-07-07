---
type: Concept
title: Ai optimization - Gemini - Llm scraper - Overview
description: Documentation for Ai optimization - Gemini - Llm scraper - Overview
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/overview
tags: [ai_optimization, gemini, llm_scraper, overview]
timestamp: 2026-07-05T18:06:06.431Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Gemini LLM Scraper API retrieves structured, detailed results or raw HTML directly from Gemini based on specified keywords, search engines, and locations. It helps users analyze Gemini's AI-generated responses to understand which sources, brands, and citations are quoted for specific queries.

### Important Parameters
* **`keyword`** *(string, required)*: The search query or prompt to submit to Gemini.
* **`location`** *(string, conditional/optional)*: The target geographical location for the search query to localize the response.
* **`pingback_url` / `postback_url`** *(string, optional)*: User-defined endpoints used in the Standard method to receive automated notifications or payloads once a task is completed.

### Constraints
* **Rate Limit**: Maximum of 2,000 API calls per minute (contact support to increase this limit).
* **Execution Timeout**: Live method execution times can take up to 120 seconds.
* **Authentication**: Requires valid API credentials (login and password/API key) from the DataForSEO dashboard.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
