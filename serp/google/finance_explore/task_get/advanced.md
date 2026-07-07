---
type: Concept
title: Serp - Google - Finance explore - Task get - Advanced
description: Documentation for Serp - Google - Finance explore - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_explore/task_get/advanced
tags: [serp, google, finance_explore, task_get, advanced]
timestamp: 2026-07-05T17:34:55.318Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance explore overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Finance Explore SERP API

This API retrieves structured search engine results (SERP) from the Google Finance Explore page, tracking real-time financial market data, trends, and news. It parses complex elements such as market indexes, currency asset pairs, earnings calendars, and financial news items into a unified, clean JSON format.

---

### Important Parameters

* **`type`** (string, Required): The search engine type to query; must be set to `finance_explore`.
* **`se_domain`** (string, Required): The specific search engine domain (e.g., `google.com`) passed within the POST array.
* **`location_code`** (string, Required): The location identifier code used to localize the financial results.
* **`language_code`** (string, Required): The language identifier code used to filter localized content.

---

### Constraints & Formats

* **Autocorrect & Spells**: The `spell` object details any query autocorrelations automatically performed by the search engine.
* **Refinement Chips**: The `refinement_chips` parameter is strictly constrained and will always return `null` for this endpoint.
* **Datetime/Timestamp Formatting**: All dates and readouts (including `datetime` and `timestamp`) must adhere strictly to the UTC format: `yyyy-mm-dd hh-mm-ss +00:00` (e.g., `2025-02-10 09:40:00 +00:00`).
* **Trend States**: The `trend` string parameter is constrained to three possible values: `up`, `down`, or `stable`.
* **Market Types**: The `market` identifier parameter belongs to a strict set of values: `US`, `Europe`, `Asia`, `Currencies`, `Crypto`, or `Futures`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
