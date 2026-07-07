---
type: Concept
title: Backlinks - Page intersection - Live
description: Documentation for Backlinks - Page intersection - Live
resource: https://docs.dataforseo.com/v3/backlinks/page_intersection/live
tags: [backlinks, page_intersection, live]
timestamp: 2026-07-05T18:55:16.118Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Page Intersection API

This API endpoint retrieves a list of referring pages that link to your specified target domains, subdomains, or URLs, while optionally excluding pages that link to your competitors. It is designed to identify valuable backlink opportunities by discovering websites that point to specific properties but omit others.

#### Key Parameters & Constraints

*   **`targets`** (Object, **Required**): A key-value map specifying up to 20 domains, subdomains (without `http://`, `https://`, or `www.`), or webpage URLs (must include absolute paths) to retrieve backlinks for.
*   **`exclude_targets`** (Array, Optional): Up to 10 domains, subdomains, or webpage URLs to exclude from the results to filter out existing backlink sources.
*   **`limit`** (Integer, Optional): The maximum number of returned backlinks per request, ranging from 1 to a maximum of 1000 (Default is 100).
*   **`filters`** (Array, Optional): Advanced filtering rules to narrow results, supporting logical operators (`and`, `or`) and comparison operators up to a maximum of 8 filters.
*   **`order_by`** (Array, Optional): Custom sorting parameters using a maximum of 3 sorting rules (e.g., `["rank,desc"]`).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
