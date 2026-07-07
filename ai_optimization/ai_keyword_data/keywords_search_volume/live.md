---
type: Concept
title: Ai optimization - Ai keyword data - Keywords search volume - Live
description: Documentation for Ai optimization - Ai keyword data - Keywords search volume - Live
resource: https://docs.dataforseo.com/v3/ai_optimization/ai_keyword_data/keywords_search_volume/live
tags: [ai_optimization, ai_keyword_data, keywords_search_volume, live]
timestamp: 2026-07-05T17:57:30.715Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai keyword data overview](../overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves real-time statistics regarding estimated search volume and historical 12-month trends for target keywords used within AI tools, calculated via Google’s "People Also Ask" SERP element data. It is a live POST request structured to handle bulk keyword list lookups tailored to specific geographical locations and languages.

---

### Important Parameters

#### Request Parameters (JSON Body)
*   `keywords` (Array of Strings, **Required**): An array of search terms to analyze. Max 1,000 keywords per request; max 250 characters per keyword.
*   `location_name` (String) or `location_code` (Integer) (**Required**): The system requires one or the other. Accepts values like `United Kingdom` or canonical IDs like `2840` (United States).
*   `language_name` (String) or `language_code` (String) (**Required**): Specifying language is mandatory utilizing either name (e.g., `English`) or standard code (e.g., `en`).
*   `tag` (String, Optional): A custom tracking string up to 255 characters returned verbatim in the payload match response.

#### Key Response Parameters
*   `tasks[].result[].items[].ai_search_volume` (Integer): Estimated current monthly AI-specific search volume for the requested query.
*   `tasks[].result[].items[].ai_monthly_searches` (Array of Objects): A rolling 12-month trend array mapping historical search volumes parsed by `year` and `month`.

---

### Constraints & Rate Limits
*   **Format:** The payload must be valid JSON matching UTF-8 encoding.
*   **Request Limits:** Up to 2,000 API calls per minute; maximum threshold of 30 concurrent simultaneous connections.
*   **Case Sensitivity:** Submitted keywords are instantly normalized and processed in lowercase format.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
