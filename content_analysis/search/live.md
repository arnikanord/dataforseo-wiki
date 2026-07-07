---
type: Concept
title: Content analysis - Search - Live
description: Documentation for Content analysis - Search - Live
resource: https://docs.dataforseo.com/v3/content_analysis/search/live
tags: [content_analysis, search, live]
timestamp: 2026-07-05T18:59:27.726Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Content Analysis Search API

This live endpoint provides detailed citation and sentiment data available across the web for a specified target keyword. It allows you to analyze and group mentions of your target terms, filtered by parameters like domain rank, page type, or language.

#### Key Parameters

* **`keyword`** (*string*, **required**): The target search term. Will be converted to lowercase. Exact phrases must be enclosed in escaped double quotes (e.g., `\"tesla palo alto\"`).
* **`keyword_fields`** (*object*, optional): Filters the dataset by targeting specific keyword locations (e.g., `title`, `main_title`, `previous_title`, `snippet`).
* **`page_type`** (*array*, optional): Filters the dataset by specific web category classifications (`"ecommerce"`, `"news"`, `"blogs"`, `"message-boards"`, `"organization"`).
* **`search_mode`** (*string*, optional): Controls citation grouping. Values are `"as_is"` (returns all matches, default) or `"one_per_domain"`.
* **`filters`** (*array*, optional): Logical rules to filter search results. Supports mathematical and regex operators up to a maximum of 8 filters.
* **`order_by`** (*array*, optional): Orders results in `"asc"` or `"desc"` format (e.g., `["content_info.sentiment_connotations.anger,desc"]`). Maximum of 3 rules allowed.
* **`offset_token`** (*string*, optional): Token used to safely paginate and fetch results beyond the 10,000 record threshold without experiencing timeouts.

#### Constraints

* **Rate Limit**: Maximum of 2,000 API calls per minute.
* **Result Limits**: The `limit` parameter accepts a minimum default of `100` and a maximum of `1000` citations per request. 
* **Tag Limitation**: The custom user-defined identifier (`tag`) is constrained to a maximum of 255 characters.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
