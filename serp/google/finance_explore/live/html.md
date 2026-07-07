---
type: Concept
title: Serp - Google - Finance explore - Live - Html
description: Documentation for Serp - Google - Finance explore - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/finance_explore/live/html
tags: [serp, google, finance_explore, live, html]
timestamp: 2026-07-05T17:35:35.637Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance explore overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google Finance Explore SERP HTML API

The Live Google Finance Explore SERP HTML API retrieves the raw HTML content from the "Explore" tab of Google Finance based on user-defined location and language settings. It allows users to scrape live search engine results pages (SERPs) in real-time using direct POST requests.

## API Endpoint
*   **Method:** `POST`
*   **URL:** `https://api.dataforseo.com/v3/serp/google/finance_explore/live/html`

## Important Parameters & Constraints

### Location Parameters *(At least one required)*
*   **`location_code`** (integer): The unique search engine location code (e.g., `2840`). Required if `location_name` is not provided.
*   **`location_name`** (string): The full name of the target search engine location (e.g., `"London,England,United Kingdom"`). Required if `location_code` is not provided.

### Language Parameters *(At least one required)*
*   **`language_code`** (string): The search engine language code (e.g., `"en"`). Required if `language_name` is not provided.
*   **`language_name`** (string): The full name of the language (e.g., `"English"`). Required if `language_code` is not provided.

### Additional Parameters
*   **`news_type`** (string, *optional*): Filters financial news on the page. Accepted values: `top_stories` (default), `local_market`, `world_markets`.
*   **`device`** (string, *optional*): The device type emulation. Only `desktop` is supported.
*   **`os`** (string, *optional*): The device operating system emulation. Only `windows` is supported.

### Constraints
*   Requests must be sent as a JSON array (`[...]`) in UTF-8 encoding.
*   Each Live SERP API request can contain **only one task** at a time.
*   A maximum rate limit of **2,000 API calls per minute** is enforced.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
