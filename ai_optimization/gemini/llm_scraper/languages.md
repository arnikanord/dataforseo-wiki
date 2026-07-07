---
type: Concept
title: Ai optimization - Gemini - Llm scraper - Languages
description: Documentation for Ai optimization - Gemini - Llm scraper - Languages
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/languages
tags: [ai_optimization, gemini, llm_scraper, languages]
timestamp: 2026-07-05T18:06:26.214Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the full list of supported languages for the Gemini LLM Scraper. It allows developers to identify valid language names and codes to optimize their AI search and scraping tasks.

### Key Parameters & Constraints

#### Request
* **HTTP Method:** `GET`
* **Endpoint:** `https://api.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/languages`
* **Headers:**
  * `Authorization`: Basic Authentication (using credentials from the DataForSEO dashboard).
  * `Content-Type`: `application/json`
* **Cost constraints:** Your account will not be charged for using this API ($0.00 cost).

#### Response
The returned JSON payload includes a `tasks` array, where each element contains a `result` array with the following fields:

* **`language_name`** (string): The full name of the supported language (e.g., "English").
* **`language_code`** (string): The standard language code compliant with the **ISO 639-1** format (e.g., "en").
