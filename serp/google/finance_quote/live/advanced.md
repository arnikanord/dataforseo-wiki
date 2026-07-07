---
type: Concept
title: Serp - Google - Finance quote - Live - Advanced
description: Documentation for Serp - Google - Finance quote - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_quote/live/advanced
tags: [serp, google, finance_quote, live, advanced]
timestamp: 2026-07-05T17:38:49.125Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance quote overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This API returns live Search Engine Results Page (SERP) data specifically extracted from Google Finance. It provides real-time financial market indexes, asset pairs, stock quotes, interactive graph coordinates, company details, quarterly/annual financial metrics, and relevant economic news.

---

### Important Request Parameters

*   **`type`** *(string)*: Must be set to `finance_quote`.
*   **`se_domain`** *(string)*: The specific search engine domain used for the query.
*   **`location_code`** *(string)*: Relates to the geographic location for the search.
*   **`language_code`** *(string)*: Relates to the language option of the search request.

---

### Important Response Parameters & Constraints

*   **`items`** *(array)*: Contains the parsed Google Finance SERP elements. Supported blocks categorized under `type` include:
    *   `google_finance_hero_groups`: Grouped market data across major sectors (`US`, `Europe`, `Asia`, `Currencies`, `Crypto`, `Futures`).
    *   `google_finance_quote`: Detailed price metrics, historical graph data arrays (`graph_items`), and trend status (`up`, `down`, `stable`).
    *   `google_finance_financial`: Complete corporate metadata containing `quarterly_metrics` and `annual_metrics` arrays with exact floats for revenue, EBITDA, and margins.
    *   `google_finance_details`: Includes core trading details such as high-low trading bands, volume, and the `pe_ratio`.
    *   `google_finance_about`: Company structural data including executive names (`ceo`), total `employees`, and founding milestones.
*   **`timestamp`** *(string)*: Highly structured date and time readout strictly formatted value constraint in UTC: `yyyy-mm-dd hh-mm-ss +00:00` (e.g., `2025-02-10 09:40:00 +00:00`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
