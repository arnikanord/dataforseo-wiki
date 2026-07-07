---
type: Concept
title: Dataforseo labs - Google - Ranked keywords - Live
description: Documentation for Dataforseo labs - Google - Ranked keywords - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/ranked_keywords/live
tags: [dataforseo_labs, google, ranked_keywords, live]
timestamp: 2026-07-05T18:33:26.627Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API returns organic, paid, and SERP-feature ranking keywords alongside granular search metrics for a specified domain or webpage. It provides extensive breakdown data including Search Intent, Keyword Difficulty, monthly search volumes, clickstream user demographics, and historical ranking changes.

---

### Important Parameters

*   **`target`** (string)  
    The target domain, subdomain, or specific webpage query whose ranked keywords you want to retrieve.
*   **`include_clickstream_data`** (boolean)  
    *Conditional Trigger:* Must be set to `true` to populate demographic distributions (age/gender) and clickstream-specific ETV (`clickstream_etv`) metrics.
*   **`location_code`** (integer)  
    The unique geographic location identifier used to filter geographic-specific keyword metrics.
*   **`language_code`** (string)  
    The language identifier used to narrow down keyword datasets.

---

### Key Constraints

*   **Task Status Range:** Status codes generated inside the `tasks` array range strictly between `10000` and `60000`.
*   **Supported SERP Item Details:** Although the system identifies over 30 SERP item types in `serp_item_types`, detailed metric payloads are strictly limited to `organic`, `paid`, `featured_snippet`, `local_pack`, and `ai_overview_reference` elements.
*   **Keyword Difficulty Scale:** The `keyword_difficulty` metric is bound to a logarithmic scale ranging strictly from `0` to `100`.
*   **Time Formatting:** All `last_updated_time` and `previous_updated_time` properties are strictly enforced in the UTC format: `"yyyy-mm-dd hh-mm-ss +00:00"`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
