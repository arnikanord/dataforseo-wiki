---
type: Concept
title: Serp - Google - Finance ticker search - Live - Advanced
description: Documentation for Serp - Google - Finance ticker search - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_ticker_search/live/advanced
tags: [serp, google, finance_ticker_search, live, advanced]
timestamp: 2026-07-05T17:40:06.332Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance ticker search overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Finance Ticker Search Advanced API

This API allows you to retrieve real-time search results for financial instruments and tickers on Google Finance based on target parameters like keyword, location, and language. Users can search for financial assets across categories such as stocks, indices, mutual funds, currencies, and futures.

#### Important Parameters & Constraints

*   `keyword` (string, **Required**): The name of the company or financial instrument to search. Maximum size is **700 characters**.
*   `location_code` (integer, **Required** if `location_name` is omitted): Representing the target geographic search engine location.
*   `location_name` (string, **Required** if `location_code` is omitted): The full name of the target search location.
*   `language_code` (string, **Required** if `language_name` is omitted): The target language code of the search engine.
*   `language_name` (string, **Required** if `language_code` is omitted): The full name of the target language.
*   `category` (string, Optional): Filters search results to a specific type of financial instrument. Allowed values: `all`, `stock`, `index`, `mutual_fund`, `currency`, `futures` (Defaults to `all`).
*   `tag` (string, Optional): A custom identifier for the API task, supporting up to **255 characters**.
*   **Rate Limits**: Accepts up to **2000 API calls per minute**, with each Live SERP API request processing **one task** at a time.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
