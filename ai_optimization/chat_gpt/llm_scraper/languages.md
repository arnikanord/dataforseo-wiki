---
type: Concept
title: Ai optimization - Chat gpt - Llm scraper - Languages
description: Documentation for Ai optimization - Chat gpt - Llm scraper - Languages
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/languages
tags: [ai_optimization, chat_gpt, llm_scraper, languages]
timestamp: 2026-07-05T18:01:25.525Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# ChatGPT LLM Scraper Languages List API

This API endpoint retrieves the full list of compatible languages generated for the ChatGPT Large Language Model (LLM) scraper. It outputs the language details structured in JSON format, containing specific ISO 639-1 language codes and common language names.

## API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/languages`

## Important Parameters & Response Fields

### Request Headers
* **Authorization:** Required (Basic Authentication using your DataForSEO credentials).
* **Content-Type:** `application/json`

### Key Response Fields
* **`tasks`** (array): Array containing the task details.
  * **`id`** (string): Unique API task identifier formatted as a UUID.
  * **`status_code`** (integer): Internal status code for the task check (e.g., `20000` for success).
  * **`result`** (array): Contains list of supported languages.
    * **`language_name`** (string): The English name of the language (e.g., "English", "French").
    * **`language_code`** (string): The standard 2-letter language code according to the **ISO 639-1** standard.

## Constraints & Rules
* **Pricing:** This API call is free of charge and your account will not be debited.
* **Authentication:** A valid login/password credential pair converted to Base64 is required.
