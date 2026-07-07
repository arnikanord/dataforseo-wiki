---
type: Concept
title: Ai optimization - Perplexity - Llm responses - Models
description: Documentation for Ai optimization - Perplexity - Llm responses - Models
resource: https://docs.dataforseo.com/v3/ai_optimization/perplexity/llm_responses/models
tags: [ai_optimization, perplexity, llm_responses, models]
timestamp: 2026-07-05T18:08:46.216Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves a list of available Perplexity AI models along with their technical capabilities and supported features. Calling this API is free of charge and helps you determine which models support reasoning, web search, and standard asynchronously scheduled data retrieval.

### Endpoint
`GET https://api.dataforseo.com/v3/ai_optimization/perplexity/llm_responses/models`

### Request Constraints & Configuration
*   **Authentication:** Requires Basic Authentication using your DataForSEO API credentials (passed in the `Authorization` header).
*   **Headers:** Must include `'Content-Type: application/json'`.

### Key Output Fields
The API returns a JSON-encoded body containing a `tasks` array. The most important data points within each model's `result` include:

*   `model_name` *(string)*: The identifier of the specific AI model.
*   `reasoning` *(boolean)*: Indicates if the model supports deep reasoning capabilities.
*   `web_search_supported` *(boolean)*: If `true`, the model can utilize real-time web search parameters.
*   `task_post_supported` *(boolean)*: If `true`, the model supports the Standard (POST-GET) asynchronous data retrieval method.
