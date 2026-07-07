---
type: Concept
title: Ai optimization - Gemini - Llm scraper - Live - Html
description: Documentation for Ai optimization - Gemini - Llm scraper - Live - Html
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/live/html
tags: [ai_optimization, gemini, llm_scraper, live, html]
timestamp: 2026-07-05T18:08:20.616Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](../overview.md) · [ai optimization overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Gemini LLM Scraper HTML API

The Gemini LLM Scraper HTML API provides raw HTML page results for specified search keywords based on Gemini LLM outputs. This live endpoint allows users to target precise locations and languages to retrieve parsed, real-time generation screens.

---

### API Endpoint
* **HTTP Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/live/html`
* **Content-Type:** `application/json`

---

### Key Request Parameters

| Parameter | Type | Required / Optional | Constraints & Descriptions |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Required** | The target search term. Supports up to 2000 characters. Special characters like `%` and `+` must be encoded as `%25` and `%2B`. |
| `location_name` | string | **Conditional** | Full name of the target location (e.g., `United States`). Required if `location_code` or `location_coordinate` is not provided. |
| `location_code` | integer | **Conditional** | Search engine location code (e.g., `2840`). Required if `location_name` or `location_coordinate` is not provided. |
| `location_coordinate` | string | **Conditional** | GPS coordinates formatted as `"latitude,longitude,radius"` (e.g., `53.476225,-2.243572,200`). |
| `language_name` | string | **Conditional** | Full name of the target language (e.g., `English`). Required if `language_code` is not provided. |
| `language_code` | string | **Conditional** | Search engine language code (e.g., `en`). Required if `language_name` is not provided. |
| `expand_citations` | boolean | Optional | If `true`, returns HTML data incorporating the expanded citation bar. Defaults to `false`. |
| `tag` | string | Optional | A user-defined task identifier (up to 255 characters) returned in the response metadata. |

---

### Important Constraints
* **Rate Limits:** Up to 2,000 API calls per minute.
* **Payload Limit:** Each request array must contain **only one** task object.
* **Response Payload:** The scraped raw HTML is returned inside the nested path `tasks[].result[].items[].html` field.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
