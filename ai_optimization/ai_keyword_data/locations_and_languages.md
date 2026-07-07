---
type: Concept
title: Ai optimization - Ai keyword data - Locations and languages
description: Documentation for Ai optimization - Ai keyword data - Locations and languages
resource: https://docs.dataforseo.com/v3/ai_optimization/ai_keyword_data/locations_and_languages
tags: [ai_optimization, ai_keyword_data, locations_and_languages]
timestamp: 2026-07-05T17:57:16.215Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai keyword data overview](overview.md) · [ai optimization overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# AI Keyword Data API Locations and Languages List

This API endpoint retrieves the complete list of locations and supported languages available within the AI Keyword Data API. It is used to identify valid location and language combinations necessary for configuring other targeted keyword research tasks.

## HTTP Request
`GET https://api.dataforseo.com/v3/ai_optimization/ai_keyword_data/locations_and_languages`

## Constraints & Rules
* **Pricing**: Your account will not be charged for using this free utility API.
* **Geographic Restrictions**: All locations in Russia and Belarus are unsupported and excluded across all DataForSEO services.
* **Authentication**: Requires Basic Authentication using your DataForSEO API credentials (`login` and `password`).

## Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks.[].result.[].location_code` | integer | Unique identifier code for the location. |
| `tasks.[].result.[].location_name` | string | Full name of the location. |
| `tasks.[].result.[].available_languages` | array | List of supported languages for the corresponding location. |
| `tasks.[].result.[].available_languages.[].language_name` | string | Full name of the language. |
| `tasks.[].result.[].available_languages.[].language_code` | string | Two-letter language code format according to the ISO 639-1 standard. |
