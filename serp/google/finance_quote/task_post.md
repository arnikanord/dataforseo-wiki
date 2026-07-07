---
type: API Endpoint
title: Serp - Google - Finance quote - Task post
description: Documentation for Serp - Google - Finance quote - Task post
resource: https://docs.dataforseo.com/v3/serp/google/finance_quote/task_post
tags: [serp, google, finance_quote, task_post]
timestamp: 2026-07-05T17:37:20.552Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance quote overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API creates real-time data extraction tasks for the "Quote" tab of Google Finance based on a specified stock ticker, location, and language. Users can post up to 100 tasks per API call (maximum 2,000 calls per minute) and retrieve the results via a unique task ID, pingback, or postback URL.

---

### Important Parameters

#### Required Parameters
*   **`keyword`** (string, max 700 chars): The ticker or stock symbol of publicly traded shares (e.g., `.DJI:INDEXDJX`).
*   **`location_code`** (integer) OR **`location_name`** (string): The search engine location code (e.g., `2840`) or full location name (e.g., `London,England,United Kingdom`).
*   **`language_code`** (string) OR **`language_name`** (string): The search engine language code (e.g., `en`) or full language name (e.g., `English`).

#### Optional Parameters
*   **`window`** (string): The time window for the financial graph. Supported values: `1D` (default), `5D`, `1M`, `6M`, `YTD`, `1Y`, `5Y`, `MAX`. *(Note: Specifying a value other than `1D` doubles the task cost).*
*   **`device`** (string): Device type limit, supports `desktop` only.
*   **`priority`** (integer): Execution priority level. Standard is `1` (default), and high priority is `2` (additional fees apply).
*   **`postback_data`** (string): Required if `postback_url` is used. Specifies payload type, supporting `advanced` or `html`.

---

### Constraints
*   **Maximum Payload:** A single POST request can contain up to 100 tasks. 
*   **Rate Limits:** Up to 2,000 API calls per minute.
*   **Character Limits:** The `keyword` field is limited to 700 characters, and the custom `tag` field is limited to 255 characters.
*   **Response Timeout:** If using pingbacks/postbacks, your server must respond within 10 seconds; otherwise, the connection times out.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
