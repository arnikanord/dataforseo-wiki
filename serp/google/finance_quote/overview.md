---
type: Concept
title: Serp - Google - Finance quote - Overview
description: Documentation for Serp - Google - Finance quote - Overview
resource: https://docs.dataforseo.com/v3/serp/google/finance_quote/overview
tags: [serp, google, finance_quote, overview]
timestamp: 2026-07-05T17:37:01.224Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Finance Quote SERP API extracts real-time financial data, market trends, stock prices, and financial news directly from the 'Quote' tab of Google Finance. It emulates specific geolocations, languages, and tickers (`keyword` parameter) to deliver highly accurate, localized search engine results.

### Important Parameters
* **`keyword`** *(string, Required)*: The specific stock ticker or company financial symbol to retrieve data for.
* **`location_name` / `location_code`** *(string/integer, Optional)*: The target geographical location for the search emulation.
* **`language_name` / `language_code`** *(string/integer, Optional)*: The language of the search results.
* **`postback_url` / `pingback_url`** *(string, Optional)*: Endpoint URLs to receive automatic notifications or data delivery upon task completion when using the Standard method.
* **`function`** *(string, Required if postback_url is used)*: The data format to retrieve; must be set to either `advanced` (parsed JSON) or `html` (raw HTML).

### Constraints
* **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute.
* **Batch Limits**: Each POST request can contain a maximum of 100 tasks.
* **Personalization**: User preferences, personalized search history, and individual user-tracking factors are excluded from the emulated SERP generation.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
