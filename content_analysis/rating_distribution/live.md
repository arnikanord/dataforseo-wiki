---
type: Concept
title: Content analysis - Rating distribution - Live
description: Documentation for Content analysis - Rating distribution - Live
resource: https://docs.dataforseo.com/v3/content_analysis/rating_distribution/live
tags: [content_analysis, rating_distribution, live]
timestamp: 2026-07-05T19:00:04.621Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Rating Distribution API endpoint provides rating distribution data for specified keywords along with associated metrics, emotional reactions, and sentiment polarity. It allows users to gather structured analytical insights on domain citations, sentiment connotations, and categorized text or page metrics.

---

### Important Parameters

#### Request Parameters (Required)
*   `keyword` (string): The target search term. Keywords are converted to lowercase. To match an exact phrase, use double quotes and backslashes (e.g., `"\"tesla palo alto\""`).

#### Request Parameters (Optional)
*   `keyword_fields` (object): Limits search to specific fields (`title`, `main_title`, `previous_title`, `snippet`).
*   `page_type` (array): Filter results by digital page types (e.g., `"ecommerce"`, `"news"`, `"blogs"`, `"message-boards"`, `"organization"`).
*   `internal_list_limit` (integer): Maximizes the number of nested elements returned (default: `1`, maximum: `20`).
*   `search_mode` (string): Grouping type for results. Supported: `as_is` (all citations) or `one_per_domain` (one citation per domain). Default: `as_is`.
*   `positive_connotation_threshold` (float): Probability index threshold for filtering positive sentiment (range: `0` to `1`, default: `0.4`).
*   `sentiments_connotation_threshold` (float): Probability index threshold for sentiment connotations (range: `0` to `1`, default: `0.4`).
*   `initial_dataset_filters` (array): Advanced filtering parameters supporting multiple logical operators with a maximum of 8 filters.
*   `rank_scale` (string): Defines scale for rank values. Supported: `one_hundred` (0–100) or `one_thousand` (0–1000). Default: `one_thousand`.

---

### Constraints
*   **Request Format:** All POST payload data must be formatted in UTF-8 JSON.
*   **Rate Limits:** Users can send up to 2,000 API calls per minute.
*   **Initial Dataset Filters:** A maximum of 8 filters can be applied to a single task request.
*   **Tag Character Limit:** The user-defined `tag` parameter is limited to 255 characters.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
