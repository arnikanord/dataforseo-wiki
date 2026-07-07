---
type: Concept
title: Serp - Google - Finance quote - Task get - Advanced
description: Documentation for Serp - Google - Finance quote - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_quote/task_get/advanced
tags: [serp, google, finance_quote, task_get, advanced]
timestamp: 2026-07-05T17:38:09.019Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance quote overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation describes the schema of search result items extracted from Google Finance SERPs (Search Engine Results Pages). It provides detailed financial structures including market indexes, stock quotes, interactive graph data, asset pairs, corporate financial metrics, and parsed news items.

---

### Important Parameters & Constraints

* **`type`** (string): Defines the type of search engine result. For this endpoint, it is fixed to `finance_quote`.
* **`timestamp` / `datetime`** (string): Timestamps representing data readout. Must follow the strict UTC format: `"yyyy-mm-dd hh-mm-ss +00:00"` (e.g., `2025-02-10 09:40:00 +00:00`).
* **`market`** (string): Represents the financial market category. Constrained to the following values: `US`, `Europe`, `Asia`, `Currencies`, `Crypto`, `Futures`.
* **`trend`** (string): Indicates financial asset projection direction. Constrained to: `up`, `down`, `stable`.
* **`item_types`** (array): Lists the parsed elements present in the response. Supported types include `google_finance_hero_groups`, `google_finance_quote`, `google_finance_compare_to`, `google_finance_news`, `google_finance_financial`, `google_finance_futures_chain`, `google_finance_details`, `google_finance_about`, `google_finance_interested`, and `google_finance_people_also_search`.
* **`refinement_chips`** (object): Always returns `null` for this specific endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
