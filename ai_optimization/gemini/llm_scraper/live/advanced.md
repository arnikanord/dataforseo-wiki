---
type: Concept
title: Ai optimization - Gemini - Llm scraper - Live - Advanced
description: Documentation for Ai optimization - Gemini - Llm scraper - Live - Advanced
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/live/advanced
tags: [ai_optimization, gemini, llm_scraper, live, advanced]
timestamp: 2026-07-05T18:08:07.138Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](../overview.md) · [ai optimization overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Live Gemini LLM Scraper provides real-time, structured results in Markdown directly from Gemini based on a specific keyword, location, and language. This endpoint is designed for synchronous, live optimization scraping and returns detailed rich snippets, source citations, tables, and images.

---

### Key Parameters
* **`keyword`** *(string, Required)*: The search term (up to 2000 characters) to pass to Gemini; special characters like `%` and `+` must be URL-encoded.
* **`location_name`** or **`location_code`** or **`location_coordinate`** *(Required)*: Geographic targeting specified via full location name, unique integer location code, or GPS coordinates (`latitude,longitude,radius`).
* **`language_name`** or **`language_code`** *(Required)*: Language targeting specified via the full language name (e.g., `English`) or language code (e.g., `en`).
* **`tag`** *(string, Optional)*: User-defined task identifier (up to 255 characters) returned in the response payload.

---

### Constraints
* **Rate Limits**: Maximum of 2000 API calls per minute.
* **Payload Limit**: Each API request is restricted to containing exactly **one task**.
* **Coordinates formatting**: Latitude and longitude support a maximum of 7 decimal digits. The search radius must fall between 199 mm and 199,999 mm.
* **Latency**: Execution and response delivery can take up to 120 seconds.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
