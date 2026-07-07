---
type: Concept
title: Serp - Google - Finance markets - Overview
description: Documentation for Serp - Google - Finance markets - Overview
resource: https://docs.dataforseo.com/v3/serp/google/finance_markets/overview
tags: [serp, google, finance_markets, overview]
timestamp: 2026-07-05T17:35:41.123Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Finance Markets SERP API allows you to retrieve real-time financial trends, stock prices, company performance insights, and financial news directly from the Google Finance "Markets" tab. It emulates precise locations, languages, and market types to deliver accurate, localized search engine results pages (SERPs) in either structured JSON or raw HTML.

### Important Parameters
* **`location`** (Required): The specific geographical location for which you want to emulate the search.
* **`language`** (Required): The language of the search results.
* **`market_type`** (Required): The specific market category on Google Finance (e.g., indexes, shares, currencies).
* **`postback_url` / `pingback_url`** (Optional): Endpoints defined to receive notifications or result payloads automatically upon task completion when using the Standard method.
* **`function`** (Required if `postback_url` is used): Specifies the data format to retrieve, either `advanced` (parsed JSON) or `html` (raw HTML).

### Constraints
* **Rate Limits**: A maximum of 2,000 combined POST and GET API calls per minute.
* **Payload Limits**: Each POST request under the Standard method can contain a maximum of 100 individual tasks.
* **Personalization**: User preferences, search history, and personalized search factors are ignored to ensure objective, localized results.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
