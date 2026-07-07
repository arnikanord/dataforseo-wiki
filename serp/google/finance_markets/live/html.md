---
type: Concept
title: Serp - Google - Finance markets - Live - Html
description: Documentation for Serp - Google - Finance markets - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/finance_markets/live/html
tags: [serp, google, finance_markets, live, html]
timestamp: 2026-07-05T17:36:56.024Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance markets overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
The Live Google Finance Markets SERP HTML API retrieves raw HTML from the "Markets" section of Google Finance in real-time, based on targeted geographical and linguistic parameters. Results are returned on-demand, allowing developers to scrape native market and financial dashboard search engine results pages.

### Endpoint
`POST https://api.dataforseo.com/v3/serp/google/finance_markets/live/html`

### Key Parameters & Constraints

*   **`location_code`** (Integer): The search engine location code (e.g., `2840`). *Required if `location_name` is not specified.*
*   **`location_name`** (String): The full name of the location (e.g., `London,England,United Kingdom`). *Required if `location_code` is not specified.*
*   **`language_code`** (String): The search engine language code (e.g., `en`). *Required if `language_name` is not specified.*
*   **`language_name`** (String): The full name of the language (e.g., `English`). *Required if `language_code` is not specified.*
*   **`market_type`** (String): The exact Google Finance market category to fetch. Supported values: `most-active` (default), `indexes`, `indexes/americas`, `indexes/europe-middle-east-africa`, `indexes/asia-pacific`, `gainers`, `losers`, `climate-leaders`, `cryptocurrencies`, `currencies`.
*   **`device`** (String): The device viewport. Only `desktop` is currently supported.
*   **Task Limits**: Up to 2,000 API calls per minute. Each payload array containing a Live SERP API call is restricted to exactly **one task** at a time.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
