---
type: Concept
title: Backlinks - Bulk pages summary - Live
description: Documentation for Backlinks - Bulk pages summary - Live
resource: https://docs.dataforseo.com/v3/backlinks/bulk_pages_summary/live
tags: [backlinks, bulk_pages_summary, live]
timestamp: 2026-07-05T18:58:15.712Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bulk Pages Summary API

This endpoint provides a comprehensive overview of backlinks and key SEO metrics for up to 1,000 pages, domains, or subdomains per request. It returns vital data such as backlink counts, referring domains, rank indexes, spam scores, and categorization of referring link attributes and locations.

#### Important Parameters & Constraints

*   **`targets`** (Array, *Required*): An array of up to 1,000 URLs, subdomains, or domains. Subdomains and domains must be specified without `https://` or `www.`, while absolute URLs must include the protocol. The target list must not span more than 100 different domains.
*   **`include_subdomains`** (Boolean, *Optional*): Determines if the subdomains for the specified targets are included in the lookup. Defaults to `true`.
*   **`rank_scale`** (String, *Optional*): Defines the scale utilized to measure rank values. Accepted values are `one_hundred` (0–100 scale) or `one_thousand` (0–1000 scale). Defaults to `one_thousand`.
*   **`tag`** (String, *Optional*): A custom, user-defined string identifier for tracking the task, capped at a maximum of 255 characters.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
