---
type: API Endpoint
title: Ai optimization - Gemini - Llm scraper - Task post
description: Documentation for Ai optimization - Gemini - Llm scraper - Task post
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/task_post
tags: [ai_optimization, gemini, llm_scraper, task_post]
timestamp: 2026-07-05T18:06:40.821Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Gemini LLM Scraper API

The Gemini LLM Scraper API enables users to submit tasks that extract highly structured results directly from Gemini, customized by target location, language, and keyword. Tasks are queued for processing asynchronously, with results retrievable via a unique task identifier (`id`) or delivered directly via configured pingback/postback URLs.

#### Key Constraints & Rate Limits
* **Maximum Rate Limit:** 2,000 API calls per minute.
* **Payload Limit:** Each POST request can contain a maximum array of 100 tasks; exceeding this triggers a `40006` error.
* **Callback Timeout:** Postback and pingback connections are aborted if the client server does not respond within 10 seconds.

#### Core Request Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Yes** | The context keyword for Gemini scraping. String limit is **2,000 characters**. Must encode special characters (e.g., `%` as `%25`, `+` as `%2B`). |
| `location_name` | string | **Conditionally** | Full name of the target search location (e.g., `United States`). Required if `location_code` or `location_coordinate` is omitted. |
| `location_code` | integer | **Conditionally** | Numeric location identifier (e.g., `2840`). Required if `location_name` or `location_coordinate` is omitted. |
| `location_coordinate`| string | **Conditionally** | GPS location in `"latitude,longitude,radius"` format (e.g., `53.476225,-2.243572,200`). Latitude/longitude support up to 7 decimal digits. |
| `language_name` | string | **Conditionally** | Full name of the language (e.g., `English`). Required if `language_code` is omitted. |
| `language_code` | string | **Conditionally** | Two-letter language code (e.g., `en`). Required if `language_name` is omitted. |
| `priority` | integer | No | Task execution priority. `1` = normal (default), `2` = high-priority (additional charges apply). |
| `postback_url` | string | No | The destination URL where compressed JSON task results are sent. |
| `postback_data` | string | **Conditionally** | Required if `postback_url` is defined. Must be set to `advanced` or `html`. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
