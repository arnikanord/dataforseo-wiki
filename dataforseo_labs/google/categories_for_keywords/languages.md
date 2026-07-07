---
type: Concept
title: Dataforseo labs - Google - Categories for keywords - Languages
description: Documentation for Dataforseo labs - Google - Categories for keywords - Languages
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/categories_for_keywords/languages
tags: [dataforseo_labs, google, categories_for_keywords, languages]
timestamp: 2026-07-05T18:40:35.415Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google Categories for Keywords API: Available Languages

This GET endpoint returns a complete list of languages supported by the Google Categories for Keywords API. Your account will not be charged for executing requests to this specific resource.

## HTTP Request
`GET https://api.dataforseo.com/v3/dataforseo_labs/google/categories_for_keywords/languages`

## Key Response Parameters

| Parameter | Type | Description / Constraints |
| :--- | :--- | :--- |
| `status_code` | integer | General API status code (e.g., `20000` for success). |
| `tasks` | array | Contains task details and the requested output list. |
| `tasks[].result` | array | Contains the list of available languages. |
| `tasks[].result[].language_name` | string | Full name of the supported language (e.g., "English"). |
| `tasks[].result[].language_code` | string | Code representing the language formatted according to **ISO 639-1** standards. |
