---
type: Concept
title: Ai optimization - Llm mentions - Aggregated metrics - Live
description: Documentation for Ai optimization - Llm mentions - Aggregated metrics - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/llm_mentions/aggregated_metrics/live
tags: [ai_optimization, llm_mentions, aggregated_metrics, live]
timestamp: 2026-07-05T17:59:15.743Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Live LLM Mentions endpoint provides real-time aggregated metrics for brand, domain, or keyword mentions across supported AI platforms like Google’s AI Overview and ChatGPT. It allows users to segment and analyze geographical, language, and source citation data for their target entities.

---

### Important Request Parameters & Constraints

*   **`target` (Array of Objects, *Required*):** Expects up to **10 target entities** containing either a `domain` or a `keyword`.
    *   **`domain` (String):** Max 63 characters, specified without `https://` or `www.`.
    *   **`keyword` (String):** Max 250 characters.
*   **`platform` (String, *Optional*):** Specifies the targeted AI engine. Accepted values: `google` (default) or `chat_gpt`.
*   **Location and Language Constraints:** 
    *   `chat_gpt` is strictly limited to `location_code: 2840` (United States) and `language_code: en` (English).
*   **`initial_dataset_filters` (Array, *Optional*):** Up to **8 raw data filters** applied before metric aggregation.
*   **`internal_list_limit` (Integer, *Optional*):** Limits returned items in sub-arrays. Value range: `1` to `20` (Default: `10`).

---

### API Constraints & Limits

*   **Endpoint:** `POST https://api.dataforseo.com/v3/ai_optimization/llm_mentions/aggregated_metrics/live`
*   **Payload Format:** JSON (UTF-8 encoded).
*   **Rate Limits:** Up to **2,000 API calls per minute**, containing only **one task** per Live API call.
*   **Execution Time:** Live responses may take up to **120 seconds**.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
