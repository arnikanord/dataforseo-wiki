---
type: Concept
title: Dataforseo labs - Google - Keyword suggestions - Live
description: Documentation for Dataforseo labs - Google - Keyword suggestions - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/keyword_suggestions/live
tags: [dataforseo_labs, google, keyword_suggestions, live]
timestamp: 2026-07-05T18:37:25.911Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Keyword Suggestions API retrieves search queries featuring a seed keyword with additional words positioned before, after, or within the phrase. It provides comprehensive metrics for each logical result, including average monthly search volume, 12-month trends, CPC, and paid competition level indices using DataForSEO's Keyword Database.

### Important Parameters

#### Required Parameters
* **`keyword`** (string): The seed keyword used to generate suggestions. The API processes the keyword string in lowercase format.

#### Optional / Configuration Parameters
* **`location_name`** or **`location_code`** (string / integer): Filters suggestions by geographic origin (e.g., `United Kingdom` or `2840` for US).
* **`language_name`** or **`language_code`** (string): Restricts the dataset to a specific language (e.g., `English` or `en`).
* **`exact_match`** (boolean): When set to `true`, the sequence of the keyword seed phrase is strictly preserved.
* **`include_clickstream_data`** (boolean): Provides advanced distribution stats (age/gender) and normalized search volumes. *Note: turning this parameter on doubles the api request credit cost.*
* **`include_serp_info`** (boolean): Fetches the raw search engine result page metadata context for each keyword suggestion.
* **`filters`** (array): Key-value rules designed to trim results down (supports logical arrays nesting up to 8 criteria).
* **`order_by`** (array): Sorting directions (`asc` or `desc`) applied on system metrics. Supports up to 3 sorting directives.
* **`limit`** (integer): Defines maximum payload payload length. Defaults to `100`; maximum allowed limit is `1000`.

### Constraints
* **Rate Limits**: Max 2000 total API requests per minute, with a concurrency threshold limit of 30 simultaneous open calls.
* **Offsetting Pagination**: Standard parameters (`offset`) should be leveraged for retrieving the first 10,000 index items; retrieval above this limit requires swapping tasks over to an `offset_token`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
