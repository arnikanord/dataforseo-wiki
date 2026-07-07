---
type: Concept
title: Dataforseo labs - Google - Related keywords - Live
description: Documentation for Dataforseo labs - Google - Related keywords - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/related_keywords/live
tags: [dataforseo_labs, google, related_keywords, live]
timestamp: 2026-07-05T18:37:00.644Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google Related Keywords API

The Related Keywords endpoint retrieves search queries appearing in the "searches related to" element of Google SERPs for a specified seed keyword. It provides valuable keyword metrics, including search volume trends, average CPC, and competition levels, based on a depth-first search of up to four levels.

### Important Parameters

- **`keyword`** (string, **Required**): The target seed keyword to generate related searches for; converted to lowercase automatically.
- **`location_name`** or **`location_code`** (string/integer, **Required**): The geographic location for the search queries (e.g., `"United Kingdom"` or `2840`).
- **`language_name`** or **`language_code`** (string, **Required**): The language of the search queries (e.g., `"English"` or `"en"`).
- **`depth`** (integer, Optional): The search depth level from `0` to `4` (default is `1`), determining the volume of generated ideas (up to 4,680 keywords at depth 4).
- **`include_clickstream_data`** (boolean, Optional): If set to `true`, returns clickstream-based metrics (results in a 2x cost multiplier).
- **`filters`** (array, Optional): Array of up to 8 filtering criteria using logical operators (e.g., `["keyword_data.keyword_info.search_volume",">",10]`).

### Constraints

- **Rate Limits**: Maximum of 2,000 API calls per minute with a limit of 30 simultaneous requests.
- **Payload Structure**: All requests must be sent as JSON in POST format containing an array of task objects (maximum of 2,000 tasks per batch).
- **Result Pagination**: The target return limit (`limit` parameter) must be between 1 and 1,000 results (default is 100).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
