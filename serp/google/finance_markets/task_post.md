---
type: API Endpoint
title: Serp - Google - Finance markets - Task post
description: Documentation for Serp - Google - Finance markets - Task post
resource: https://docs.dataforseo.com/v3/serp/google/finance_markets/task_post
tags: [serp, google, finance_markets, task_post]
timestamp: 2026-07-05T17:35:55.718Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance markets overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Finance Markets API

The Google Finance Markets API provides real-time financial market data from Google Finance’s ‘Markets’ tab based on your specified location, language, and market type parameters. It allows programmatic task generation to track financial movements like gainers, losers, and active cryptocurrencies.

---

### Important Constraints
* **Rate Limits:** Up to 2,000 API calls per minute.
* **Payload Limits:** A maximum of 100 tasks can be sent per single POST request. Tasks exceeding this list will return a `40006` error.
* **Callback Timeout:** If using a callback system (`postback_url` or `pingback_url`), your server must respond within 10 seconds or else the task will default to the 'Tasks Ready' queue.

---

### Key Parameters

#### Required Parameters (Conditional)
You must specify at least one location parameter and one language parameter in your payload:

* **Location (Pick One):**
  * `location_code` *(integer)*: The search engine location code (e.g., `2840`).
  * `location_name` *(string)*: The full name of the region (e.g., `London,England,United Kingdom`).
* **Language (Pick One):**
  * `language_code` *(string)*: The search engine language code (e.g., `en`).
  * `language_name` *(string)*: The full name of the language (e.g., `English`).

#### Optional Parameters
* **`market_type`** *(string)*: Defines the market category target. 
  * *Values:* `most-active` (Default), `indexes`, `indexes/americas`, `indexes/europe-middle-east-africa`, `indexes/asia-pacific`, `gainers`, `losers`, `climate-leaders`, `cryptocurrencies`, `currencies`.
* **`device`** *(string)*: Device type for results. Supported value: `desktop`.
* **`priority`** *(integer)*: Task processing speed priority. `1` for normal execution (default) or `2` for high priority (additional costs apply).
* **`postback_url`** *(string)*: The custom URL where compressed task results are delivered via POST upon completion.
* **`postback_data`** *(string)*: Required only if `postback_url` is used. Supported values: `advanced`, `html`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
