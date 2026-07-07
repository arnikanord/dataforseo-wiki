---
type: Concept
title: Domain analytics - Technologies - Domains by html terms - Live
description: Documentation for Domain analytics - Technologies - Domains by html terms - Live
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/domains_by_html_terms/live
tags: [domain_analytics, technologies, domains_by_html_terms, live]
timestamp: 2026-07-05T18:30:50.704Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](../overview.md) · [domain analytics overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint provides a list of domains derived from the specific HTML terms, tags, elements, or attributes used on their homepages. It also returns associated data such as the domains' technology profiles, traffic languages, country codes, and metadata.

### **API Endpoint**
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/domain_analytics/technologies/domains_by_html_terms/live`

### **Most Important Parameters**
* **`search_terms`** *(Array of Strings, Required)*: The target HTML elements, tags, attributes, or content to search for. Max 10 items.
* **`keywords`** *(Array of Strings, Optional)*: Target keywords to filter domains by their title, description, or meta keywords. Max 10 items.
* **`mode`** *(String, Optional)*: Search mode logic. Supported values: `entry` (default) or `strict_entry`.
* **`filters`** *(Array, Optional)*: Custom filtering conditions (e.g., country, rank). Max 8 filters.
* **`order_by`** *(Array of Strings, Optional)*: Sorting rules (e.g., `["last_visited,desc"]`). Max 3 sorting rules.
* **`limit`** *(Integer, Optional)*: Maximum number of returned domains. Default: `100`, Max: `10000`.
* **`offset_token`** *(String, Optional)*: Token used to paginate beyond the 10,000 result limit for massive queries.

### **Constraints**
* **Request Limit:** Up to 2,000 API requests per minute.
* **Array Constraints:** The search terms and keywords arrays are restricted to a maximum of 10 elements each.
* **Offset Limit:** The sum of `limit` and `offset` must not exceed `10,000` unless an `offset_token` is utilized.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
