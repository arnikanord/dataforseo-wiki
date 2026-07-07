---
type: Concept
title: Content analysis - Phrase trends - Live
description: Documentation for Content analysis - Phrase trends - Live
resource: https://docs.dataforseo.com/v3/content_analysis/phrase_trends/live
tags: [content_analysis, phrase_trends, live]
timestamp: 2026-07-05T19:00:28.031Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Phrase Trends API provides comprehensive historical and sentiment data on all citations of a target keyword or phrase within a specified date range. It allows users to track mention frequencies, analyze sentiment connotations, and group results by day, week, or month.

---

### Important Parameters

#### Request (POST)
*   **`keyword`** (string, *Required*): The target keyword or exact phrase (using double quotes and backslashes like `\"tesla palo alto\"`) to search for.
*   **`date_from`** (string, *Required*): The start date of the time range in `"yyyy-mm-dd"` format (historical data is available from `2022-10-31`).
*   **`date_to`** (string, *Optional*): The end date of the time range in `"yyyy-mm-dd"` format; defaults to the current date.
*   **`search_mode`** (string, *Optional*): Groups results either as `as_is` (all citations) or `one_per_domain` (one citation per domain). Default is `as_is`.
*   **`date_group`** (string, *Optional*): The time interval used to group the retrieved trend data. Supported values are `day`, `week`, or `month` (default).
*   **`initial_dataset_filters`** (array, *Optional*): An array of search filters (maximum of 8) using logical operators to filter results by specific criteria like domain or citation ranks.

#### Response
*   **`result.total_count`** (integer): The total number of relevant database results matching the query.
*   **`result.rank`** (integer): Normalized, aggregated rank value calculated on a 0–100 or 0–1000 scale.
*   **`result.sentiment_connotations`** (object): Emotional reaction metrics (e.g., `"happiness"`, `"anger"`, `"sadness"`).
*   **`result.connotation_types`** (object): General sentiment polarity grouping counts (`"positive"`, `"neutral"`, `"negative"`).

---

### Constraints
*   **Rate Limits**: A maximum of 2,000 API calls per minute is allowed.
*   **Payload Size**: Standard HTTP POST rules apply using UTF-8-encoded JSON structures.
*   **Parameter Limits**: The `initial_dataset_filters` parameter accepts a maximum of 8 filters per request.
*   **Array Limits**: The `internal_list_limit` restricts nested arrays (such as `top_domains` and `countries`) to a maximum value of 20 elements (default is 1).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
