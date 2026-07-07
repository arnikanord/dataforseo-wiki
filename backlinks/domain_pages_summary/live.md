---
type: Concept
title: Backlinks - Domain pages summary - Live
description: Documentation for Backlinks - Domain pages summary - Live
resource: https://docs.dataforseo.com/v3/backlinks/domain_pages_summary/live
tags: [backlinks, domain_pages_summary, live]
timestamp: 2026-07-05T18:55:50.512Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint returns detailed summary data on backlinks and related metrics for each page of a specified target domain, subdomain, or webpage. It provides insight into link counts, referring domains, top-level domains, link attributes, and ranking metrics on a customizable scale.

### Key Parameters

*   `target` (string, **required**): The domain, subdomain (specified without `https://` and `www.`), or webpage (specified as an absolute URL) to retrieve summary data for.
*   `limit` (integer, *optional*): The maximum number of returned anchors (default: `100`, max: `1000`).
*   `internal_list_limit` (integer, *optional*): Limits elements within internal arrays, such as referring domains or link types (default: `10`, max: `1000`).
*   `backlinks_status_type` (string, *optional*): Filter for returned or counted backlinks. Accepted values are `all`, `live` (default), and `lost`.
*   `filters` (array, *optional*): Array containing up to 8 filtering criteria using logical operators (`and`, `or`) and comparison operators (e.g., `=`, `>`, `like`).
*   `backlinks_filters` (array, *optional*): An initial filter applied to the backlinks dataset prior to metric aggregation (e.g., target only `"dofollow"` links).
*   `rank_scale` (string, *optional*): Scale used for calculating ranking metrics. Accepted values are `one_hundred` (0–100) or `one_thousand` (default, 0–1000).

### Constraints

*   Maximum of 8 conditions in the `filters` array.
*   Maximum of 3 sorting rules allowed in the `order_by` array.
*   User-defined identifier tags (`tag`) must not exceed 255 characters.
*   JSON request payloads must use UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
