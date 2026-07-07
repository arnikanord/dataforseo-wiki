---
type: Concept
title: Ai optimization - Gemini - Llm scraper - Locations
description: Documentation for Ai optimization - Gemini - Llm scraper - Locations
resource: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_scraper/locations
tags: [ai_optimization, gemini, llm_scraper, locations]
timestamp: 2026-07-05T18:06:15.720Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Gemini LLM Scraper Locations List API

This API endpoint retrieves a detailed list of supported geographical locations that can be targeted when configuring scraping tasks with the Gemini Large Language Model. Users can optionally filter these locations by country code to narrow down the search results.

## Important Parameters

* **`country`** *(string, Optional)*: Passed in the request payload to filter the list of retrieved locations by a specific country (e.g., `"us"`).
* **`result`** *(array, Response)*: Contains details for matching locations, including:
  * **`location_code`** *(integer)*: The unique identifier for the location.
  * **`location_name`** *(string)*: The full display name of the location.
  * **`location_code_parent`** *(integer)*: The parent ID associated with higher-level administrative divisions.
  * **`country_iso_code`** *(string)*: The ISO country code mapping to the location.

## Constraints

* All locations in **Russia** and **Belarus** are unsupported across all DataForSEO services.
* Requires **Basic Authentication** credentials (API login and password) to be passed in the `Authorization` header.
