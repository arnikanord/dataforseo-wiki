---
type: Concept
title: Ai optimization - Claude - Llm responses - Models
description: Documentation for Ai optimization - Claude - Llm responses - Models
resource: https://docs.dataforseo.com/v3/ai_optimization/claude/llm_responses/models
tags: [ai_optimization, claude, llm_responses, models]
timestamp: 2026-07-05T18:03:16.519Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This GET API endpoint retrieves a list of available Claude AI models supported by the DataForSEO platform. It provides key capability details for each model, such as support for reasoning, web search, and POST-GET (Standard) data retrieval methods.

### Endpoint
`GET https://api.dataforseo.com/v3/ai_optimization/claude/llm_responses/models`

### Important Parameters & Constraints

#### Headers
*   **Authorization** (`string`, *Required*): Basic Authorization credentials (Base64-encoded `login:password`).
*   **Content-Type** (`string`, *Required*): Must be set to `application/json`.

#### Key Response Fields (`result` array)
*   **`model_name`** (`string`): The precise name/identifier of the supported Claude AI model.
*   **`reasoning`** (`boolean`): Indicates whether the model supports advanced reasoning capabilities.
*   **`web_search_supported`** (`boolean`): Indicates if the model can be used with the `web_search` parameter.
*   **`task_post_supported`** (`boolean`): Indicates if standard asynchronous (POST-GET) data retrieval is supported for the model.

#### Constraints & Pricing
*   Calling this API to retrieve the list of models does not incur any charges to your DataForSEO account.
