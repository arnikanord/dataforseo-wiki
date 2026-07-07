---
type: Concept
title: Dataforseo labs - Google - Bulk keyword difficulty - Live
description: Documentation for Dataforseo labs - Google - Bulk keyword difficulty - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/bulk_keyword_difficulty/live
tags: [dataforseo_labs, google, bulk_keyword_difficulty, live]
timestamp: 2026-07-05T18:37:54.315Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bulk Keyword Difficulty API

This endpoint provides the Keyword Difficulty metric for up to 1,000 keywords in a single request, estimating the relative difficulty of ranking in the top-10 organic search results on a logarithmic scale from 0 to 100. It allows users to optimize and retrieve difficulty metrics efficiently by targeting specific search engine locations and languages.

---

### Important Parameters

* **`keywords`** *(array of strings, Required)*: An array of target keywords (maximum of 1,000 per request) to retrieve difficulty data for.
* **`location_name`** *(string, Conditional)*: The full name of the target location (e.g., `"United Kingdom"`); required if `location_code` is not provided.
* **`location_code`** *(integer, Conditional)*: The unique numeric code of the target location (e.g., `2840`); required if `location_name` is not provided.
* **`language_name`** *(string, Conditional)*: The full name of the target language (e.g., `"English"`); required if `language_code` is not provided.
* **`language_code`** *(string, Conditional)*: The unique code of the target language (e.g., `"en"`); required if `language_name` is not provided.
* **`tag`** *(string, Optional)*: A user-defined identifier for the task, limited to 255 characters.

---

### Constraints

* **Rate Limits**: Maximum of 2,000 API calls per minute and a maximum of 30 simultaneous requests.
* **Keyword Limits**: Up to 1,000 keywords are allowed in the `keywords` array per task.
* **Data Format**: All payload data must be formatted in JSON with UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
