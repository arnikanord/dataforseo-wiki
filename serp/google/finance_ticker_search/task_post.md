---
type: API Endpoint
title: Serp - Google - Finance ticker search - Task post
description: Documentation for Serp - Google - Finance ticker search - Task post
resource: https://docs.dataforseo.com/v3/serp/google/finance_ticker_search/task_post
tags: [serp, google, finance_ticker_search, task_post]
timestamp: 2026-07-05T17:39:20.616Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance ticker search overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Finance Ticker Search API

This API allows you to submit tasks to search for financial instruments and tickers available on Google Finance based on target keywords, locations, and languages. You can retrieve results using a unique task identifier or receive them automatically via configured pingback/postback URLs.

#### Important Parameters

*   **`keyword`** (string, *Required*): The company or financial instrument name to search for (maximum 700 characters).
*   **`location_code`** (integer, *Required* if `location_name` is omitted): Unique numerical identifier for the search engine location (e.g., `2840`).
*   **`location_name`** (string, *Required* if `location_code` is omitted): Full text name of the location (e.g., `"London,England,United Kingdom"`).
*   **`language_code`** (string, *Required* if `language_name` is omitted): Sub-two-letter language identifier code (e.g., `"en"`).
*   **`language_name`** (string, *Required* if `language_code` is omitted): Full text name of the language (e.g., `"English"`).
*   **`category`** (string, *Optional*): Filters results by financial asset class. Supported values: `all`, `stock`, `index`, `mutual_fund`, `currency`, `futures` (Defaults to `all`).
*   **`priority`** (integer, *Optional*): Task urgency level. `1` for normal execution queue, `2` for high priority (additional charges apply).

#### Constraints

*   **Format**: Requests must be POSTed as standard JSON payload (UTF-8 encoded).
*   **Rate Limits**: Maximum of 2,000 API calls per minute; each POST request must contain no more than 100 individual tasks.
*   **Timeout Handling**: If using pingback/postback callbacks, your endpoint server must respond within 10 seconds to prevent the connection from being aborted.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
