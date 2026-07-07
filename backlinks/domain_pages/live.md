---
type: Concept
title: Backlinks - Domain pages - Live
description: Documentation for Backlinks - Domain pages - Live
resource: https://docs.dataforseo.com/v3/backlinks/domain_pages/live
tags: [backlinks, domain_pages, live]
timestamp: 2026-07-05T18:55:37.845Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Domain Pages API Integration

This endpoint provides a detailed overview of domain pages along with associated backlink data for each page belonging to a specified target domain or subdomain. It allows users to retrieve crawled URL metrics, meta data, and detailed backlink profile breakdowns.

*   **Endpoint:** `POST https://api.dataforseo.com/v3/backlinks/domain_pages/live`
*   **Format:** JSON (UTF-8 encoding)

---

### Important Request Parameters & Constraints

| Parameter | Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `target` | string | **Required** | Domain or subdomain specified without `https://` or `www.` (e.g., `forbes.com`). |
| `limit` | integer | Optional | Maximum number of pages returned. Min: `1`, Max: `1000`, Default: `100`. |
| `offset` | integer | Optional | Offset in the results array. Default: `0`. |
| `internal_list_limit` | integer | Optional | Maximum number of elements within internal arrays (e.g., TLDs, attributes). Max: `1000`, Default: `10`. |
| `backlinks_status_type` | string | Optional | Filter by backlink status. Allowed values: `all`, `live`, `lost`. Default: `live`. |
| `filters` | array | Optional | Array of up to **8 logical filters** using operators like `=`, `<>`, `like`, `match`, etc. |
| `order_by` | array | Optional | Custom sorting rules (Max **3 rules**). Usage: `["page_summary.backlinks,desc"]`. |
| `backlinks_filters` | array | Optional | Filters initial backlinks included in aggregated metric calculations (e.g., `["dofollow", "=", true]`). |
| `include_subdomains` | boolean | Optional | Include target's subdomains. Default: `true`. |
| `exclude_internal_backlinks`| boolean | Optional | Exclude subdomain-to-domain backlinks. Default: `true`. |
| `rank_scale` | string | Optional | Define calculation scale for ranking. Options: `one_hundred`, `one_thousand` (default). |
| `tag` | string | Optional | User-defined identifier, max 255 characters. |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
