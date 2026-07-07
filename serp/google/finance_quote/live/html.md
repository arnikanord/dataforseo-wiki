---
type: Concept
title: Serp - Google - Finance quote - Live - Html
description: Documentation for Serp - Google - Finance quote - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/finance_quote/live/html
tags: [serp, google, finance_quote, live, html]
timestamp: 2026-07-05T17:38:55.850Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance quote overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

The Live Google Finance Quote SERP HTML API retrieves raw HTML data from the 'Quote' tab of Google Finance for localized, real-time stock and security monitoring. By targeting specific stock tickers or index symbols, users can access raw search engine results pages tailored to distinct localized settings.

### Endpoint
`POST https://api.dataforseo.com/v3/serp/google/finance_quote/live/html`

### Key Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Yes** | Ticker or stock symbol (e.g., `NASDAQ-100`). Maximum 700 characters. Special characters like `%` and `+` must be URL-encoded as `%25` and `%2B` respectively. |
| `location_code` | integer | **Conditional** | Search engine location code (e.g., `2840`). Required if `location_name` is omitted. |
| `location_name` | string | **Conditional** | Full name of the search engine location (e.g., `London,England,United Kingdom`). Required if `location_code` is omitted. |
| `language_code` | string | **Conditional** | Search engine language code (e.g., `en`). Required if `language_name` is omitted. |
| `language_name` | string | **Conditional** | Full name of the search engine language (e.g., `English`). Required if `language_code` is omitted. |
| `device` | string | No | Device type to simulate. Only supported value: `desktop`. |
| `window` | string | No | Timeframe window for the Google Finance quote graph. Supported values: `1D` (default), `5D`, `1M`, `6M`, `YTD`, `1Y`, `5Y`, `MAX`. |

### Constraints & Rate Limits
* **Format:** Data must be sent in a JSON-encoded array (UTF-8) via the POST method.
* **Rate Limits:** Maximum of 2,000 API calls per minute. 
* **Payload Limit:** Each Live SERP API call can contain only one task object at a time.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
