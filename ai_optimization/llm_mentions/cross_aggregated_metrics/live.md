---
type: Concept
title: Ai optimization - Llm mentions - Cross aggregated metrics - Live
description: Documentation for Ai optimization - Llm mentions - Cross aggregated metrics - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/llm_mentions/cross_aggregated_metrics/live
tags: [ai_optimization, llm_mentions, cross_aggregated_metrics, live]
timestamp: 2026-07-05T17:59:30.523Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live LLM Mentions Cross Aggregated Metrics API

The Live LLM Mentions endpoint provides real-time aggregated metrics grouped by custom keys for mentions of keywords or domains across specific AI platforms. It allows SEO and AI optimization teams to run comparative analyses on how brands or products are cited within generative search engines like Google’s AI Overview or ChatGPT.

---

### Important Parameters

#### Request Body (JSON Array of Objects)
*   **`targets`** (*array*, **Required**): An array containing between 2 and 10 target objects to compare.
    *   **`aggregation_key`** (*string*, **Required**): The unique grouping identifier (max 250 characters) to label and aggregate results.
    *   **`target`** (*array*, **Required**): An array of up to 10 domain and/or keyword objects.
        *   **`domain`** (*string*, Required if `keyword` is omitted): Target domain (max 63 characters) without prefixes like `https://` or `www.`.
        *   **`keyword`** (*string*, Required if `domain` is omitted): Target keyword (max 250 characters).
*   **`platform`** (*string*, Optional): The target AI platform to analyze. Supported values: `google` (default) or `chat_gpt`.
*   **`location_code`** (*integer* / **`location_name`** *string*, Optional): The geographical filter. Defaults to `2840` (United States). *Note: `chat_gpt` is only available in the US.*
*   **`language_code`** (*string* / **`language_name`** *string*, Optional): The language filter. Defaults to `en` (English). *Note: `chat_gpt` is only available in English.*
*   **`initial_dataset_filters`** (*array*, Optional): Custom expressions to filter raw datasets (max 8 filters) prior to metric aggregation.

---

### Constraints & Limitations
*   **Rate Limits:** A maximum of 2,000 API calls per minute is allowed, with each Live API call containing only one task.
*   **Execution Time:** The endpoint is fully synchronous and live, with query execution times taking up to 120 seconds.
*   **Unsupported Metrics:** The `impressions` output field is deprecated and will always return `null`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
