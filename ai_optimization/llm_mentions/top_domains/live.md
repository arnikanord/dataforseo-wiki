---
type: Concept
title: Ai optimization - Llm mentions - Top domains - Live
description: Documentation for Ai optimization - Llm mentions - Top domains - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/llm_mentions/top_domains/live
tags: [ai_optimization, llm_mentions, top_domains, live]
timestamp: 2026-07-05T17:59:00.712Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Live LLM Mentions Top Domains API

The Live LLM Mentions Top Domains endpoint provides aggregated LLM mentions metrics grouped by the most frequently mentioned domains for a specified target entity. The data represents visibility and citation performance across selected AI engines such as Google’s AI Overview or ChatGPT.

---

### Important Parameters

*   **`target`** (Array of Objects, *Required*): An array specifying up to 10 target entities. Each object inside must contain either a `domain` (up to 63 characters, excluding protocol or `www.`) or a `keyword` (up to 250 characters).
*   **`platform`** (String, *Optional*): The target AI platform. Supported values are `google` (default) or `chat_gpt`.
*   **`location_code`** / **`location_name`** (Integer / String, *Optional*): The geographical area for the search. Defaults to code `2840` (United States). *Note: `chat_gpt` is currently restricted to the United States only.*
*   **`language_code`** / **`language_name`** (String, *Optional*): The query language. Defaults to `en` (English). *Note: `chat_gpt` is restricted to English only.*
*   **`initial_dataset_filters`** (Array, *Optional*): Code-based expressions filters (maximum of 8) applied to raw mentions before aggregation (e.g., matching range requirements for AI search volume).

---

### Constraints

*   **Execution Time:** Real-time generation can take up to 120 seconds.
*   **Limits:** The API allows up to 2000 calls per minute, with each POST request limited to exactly one task. 
*   **Response Limits:** The maximum pagination limits for properties `items_list_limit` and `internal_list_limit` are restricted to a range between `1` and `10` (default is `5`).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
