---
type: Concept
title: Ai optimization - Llm mentions - Search - Live
description: Documentation for Ai optimization - Llm mentions - Search - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/llm_mentions/search/live
tags: [ai_optimization, llm_mentions, search, live]
timestamp: 2026-07-05T17:58:21.143Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Live LLM Mentions Search API provides real-time mention data and related optimization metrics from AI-driven search models on Google (AI Overviews) and ChatGPT. It allows businesses to track how frequently, and in what context, their brand, domain, or specified keywords are cited in AI-generated answers and search sources.

### Important Parameters

* **`target`** *(Array of Objects, Required)*: A list of up to 10 criteria containing either `domain` properties (domain name up to 63 characters, filter type, subdomains inclusion, and search scope) or `keyword` properties (keyword string up to 250 characters, match type, and search scope).
* **`platform`** *(String, Optional)*: The AI platform to retrieve data from; accepts `google` (default) or `chat_gpt`.
* **`location_code` / `location_name`** *(Integer/String, Optional)*: The geographic location for the search (defaults to United States / `2840`). Note that `chat_gpt` is strictly restricted to the United States.
* **`language_code` / `language_name`** *(String, Optional)*: The language parameter of the search (defaults to English / `en`). Note that `chat_gpt` only supports English.
* **`limit`** *(Integer, Optional)*: The maximum number of results returned per request (default: `100`, max: `1000`).

### Constraints

* **Platform Restrictions**: When leveraging the `chat_gpt` platform choice, location is restricted solely to `United States` (`2840`) and language is limited exclusively to `English` (`en`).
* **Execution Limit**: Up to 2,000 API requests can be sent per minute, and each individual live call must contain exactly one task array.
* **Response Timeout**: Call execution may take up to 120 seconds.
* **Pagination Bounds**: The maximum offset limit is `9,000`. For retrieving over 20,000 total results, the unique `search_after_token` from the previous response must be specified inside an identical follow-up request.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
