---
type: Concept
title: Serp - Google - Finance ticker search - Overview
description: Documentation for Serp - Google - Finance ticker search - Overview
resource: https://docs.dataforseo.com/v3/serp/google/finance_ticker_search/overview
tags: [serp, google, finance_ticker_search, overview]
timestamp: 2026-07-05T17:39:01.344Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Finance Ticker Search SERP API retrieves real-time or historical data on financial instruments (such as stocks, futures, and asset pairs) from Google Finance based on specific keywords, locations, and languages. It supports both high-speed "Live" retrieval and cost-effective "Standard" (POST/GET) delivery methods to accommodate different integration workflows.

### Important Parameters

* **`keyword`** (string, Required): The name of the company, market, or financial instrument to search for.
* **`location_name` / `location_code`** (string/integer, Optional): The location for which the search is emulated to ensure accurate localized SERP data.
* **`language_name` / `language_code`** (string, Optional): The language of the search results.
* **`priority`** (integer, Optional): Defines execution speed for the Standard method (`1` for Normal, `2` for High).
* **`postback_url` / `pingback_url`** (string, Optional): Endpoints for receiving automated notifications or payload delivery upon task completion.

### Constraints

* **Rate Limits**: A maximum of 2,000 total POST and GET API calls per minute is allowed.
* **Payload Limits**: Each POST request can contain a maximum of 100 individual tasks.
* **Personalization**: User preferences, search history, and personalized search factors are ignored to ensure unbiased search results.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
