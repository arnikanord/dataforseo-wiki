---
type: Concept
title: Ai optimization - Llm mentions - Top pages - Live
description: Documentation for Ai optimization - Llm mentions - Top pages - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/llm_mentions/top_pages/live
tags: [ai_optimization, llm_mentions, top_pages, live]
timestamp: 2026-07-05T17:58:46.814Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live LLM Mentions Top Pages API

The Live LLM Mentions Top Pages endpoint provides aggregated mention metrics from AI systems, grouped by the most frequently cited target pages. This tool allows users to analyze real-time visibility and citation frequencies across Google's AI Overview or ChatGPT for specific domain or keyword queries.

#### Key Parameters

*   **`target`** (array, *Required*): An array of up to 10 lookup entities. Each entity object must contain either a `domain` (up to 63 characters) or a `keyword` (up to 250 characters).
*   **`platform`** (string, *Optional*): The target AI system to query; accepts `google` (default) or `chat_gpt`.
*   **`location_code` / `location_name`** (integer/string, *Optional*): Target geographical location (default standard value is `2840` for United States). *Note: `chat_gpt` requests are restricted exclusively to the United States.*
*   **`language_code` / `language_name`** (string, *Optional*): Content language (default is `en`). *Note: `chat_gpt` is limited to English only.*
*   **`links_scope`** (string, *Optional*): Source parameter for links extraction; accepts `sources` (default) or `search_results`.
*   **`initial_dataset_filters`** (array, *Optional*): An array of up to 8 logical filter expressions applied as raw filters prior to metric aggregation.

#### Constraints

*   Only one task can be dispatched per individual API call, with a global limitation of up to 2,000 API requests per minute.
*   The raw HTTP POST payload must be represented in JSON format utilizing UTF-8 character encoding.
*   Live query tasks carry an execution duration limit of up to 120 seconds.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
