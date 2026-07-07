---
type: Concept
title: Serp - Google - Finance markets - Task get - Advanced
description: Documentation for Serp - Google - Finance markets - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_markets/task_get/advanced
tags: [serp, google, finance_markets, task_get, advanced]
timestamp: 2026-07-05T17:36:20.717Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance markets overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Finance Markets API Response

This API endpoint retrieves details and structured search engine results (SERP) from Google Finance. It provides real-time financial market metrics, news, and asset performance indicators categorized by region, asset type, and search relevance.

### Important Parameters & Constraints

*   **`type`** (string): Must equal `finance_markets` for this specific search engine dataset.
*   **`se_domain`** (string): The search engine domain used to perform the query, defined in the initial POST request.
*   **`datetime` / `timestamp`** (string): Must be structured in the UTC format: `"yyyy-mm-dd hh-mm-ss +00:00"` (e.g., `"2025-02-10 09:40:00 +00:00"`).
*   **`item_types`** (array): Restricts returned SERP payload items to these verified categories:
    *   `google_finance_hero_groups`
    *   `google_finance_explore_market_trends`
    *   `google_finance_news`
    *   `google_finance_interested`
    *   `google_finance_people_also_search`
*   **`market`** (string): Identifies financial regions; must be one of: `US`, `Europe`, `Asia`, `Currencies`, `Crypto`, `Futures`.
*   **`trend`** (string): Growth trend classification that is constrained to: `up`, `down`, `stable`.
*   **`refinement_chips`** (object): Always returns `null` for this specific dataset.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
