---
type: Concept
title: Backlinks - Competitors - Live
description: Documentation for Backlinks - Competitors - Live
resource: https://docs.dataforseo.com/v3/backlinks/competitors/live
tags: [backlinks, competitors, live]
timestamp: 2026-07-05T18:54:40.510Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of competitor websites that share part of the backlink profile with a target website, along with their PageRank-style rank and backlink intersection count. It allows real-time domain, subdomain, and page-level competitor competitive analysis via a POST request.

---

### Important Parameters

*   **`target` (string | Required):** The domain, subdomain (without `https://` and `www.`), or webpage (absolute URL including protocol) to find competitor domains for.
*   **`filters` (array | Optional):** Filtering parameters (maximum of 8 filters) using logical operators to narrow results down by fields like `rank` and `intersections`.
*   **`order_by` (array | Optional):** Rules to sort results (maximum of 3 sorting rules, e.g., `["rank,desc"]`).
*   **`limit` (integer | Optional):** Maximum number of returned domains. Default: `100`; Maximum: `1000`.
*   **`exclude_large_domains` (boolean | Optional):** Excludes large systemic domains (e.g., Google or Amazon) from the final results if set to `true`. Default: `true`.
*   **`rank_scale` (string | Optional):** Determines the scale for displaying domain and page ranks. Supported values are `one_hundred` (0-100) and `one_thousand` (0-1000). Default: `one_thousand`.

---

### Constraints & Server Rules

*   **Format:** All request data must be wrap in a JSON array and sent via POST using UTF-8 encoding.
*   **Authentication:** Requires Basic Authentication using your DataForSEO API credentials.
*   **Rate & Limits:** `offset` works in conjunction with `limit` for pagination over the database results.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
