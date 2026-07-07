---
type: Concept
title: Ai optimization - Llm mentions - Locations and languages
description: Documentation for Ai optimization - Llm mentions - Locations and languages
resource: https://docs.dataforseo.com/v3/ai_optimization/llm_mentions/locations_and_languages
tags: [ai_optimization, llm_mentions, locations_and_languages]
timestamp: 2026-07-05T17:58:06.515Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves the complete list of locations and languages supported by the AI Optimization LLM Mentions API. It returns details on supported Large Language Model (LLM) platforms, such as Google and ChatGPT, for each location and language combination.

### API Endpoint

* **Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/ai_optimization/llm_mentions/locations_and_languages`
* **Price:** Free (Your account will not be charged)

### Key Constraints

* **Platform Availability:** `chat_gpt` data is restricted strictly to the **United States** and **English** language.
* **Geographical Restrictions:** All locations in Russia and Belarus are unsupported due to service restrictions.

### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `location_code` | integer | Unique identifier for the supported location. |
| `location_name` | string | Full name of the supported geographical location. |
| `available_languages` | array | List of supported languages for the matching location, contains details such as `language_name` and `language_code` (ISO 639-1). |
| `available_platforms` | array | Sources of data supported for the location/language combination. Currently supports `google` and `chat_gpt`. |
| `responses_count` | integer | Total number of LLM responses indexed in the database for the given location and language parameters. |
