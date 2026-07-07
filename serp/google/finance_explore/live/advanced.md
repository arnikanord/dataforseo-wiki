---
type: Concept
title: Serp - Google - Finance explore - Live - Advanced
description: Documentation for Serp - Google - Finance explore - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_explore/live/advanced
tags: [serp, google, finance_explore, live, advanced]
timestamp: 2026-07-05T17:35:25.504Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance explore overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API documentation details the structured JSON response returned from scraping organic and structured financial components on Google Finance. It enables developers to extract real-time stock market indexes, asset pairs, financial news, earnings calendars, and market trends.

### Important Parameters & Constraints

*   **`type`** (string, Required): The search engine type, which must be set to `finance_explore`.
*   **`items`** (array): Nested list of search result elements containing structured objects (e.g., indexes, currency pairs, news, calendars).
*   **`timestamp`** (string): Standardized readout date and time returned strictly in the UTC format: `yyyy-mm-dd hh-mm-ss +00:00`.
*   **`trend`** (string): Categorical market direction metric restricted to three possible values: `up`, `down`, or `stable`.
*   **`market`** (string): Supported geographic and financial market groupings limited to: `US`, `Europe`, `Asia`, `Currencies`, `Crypto`, `Futures`.
*   **`refinement_chips`** (object): Constant parameter constraint that will always return `null` in this specific setup.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
