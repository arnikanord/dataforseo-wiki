---
type: Concept
title: Domain analytics - Technologies - Aggregation technologies - Live
description: Documentation for Domain analytics - Technologies - Aggregation technologies - Live
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/aggregation_technologies/live
tags: [domain_analytics, technologies, aggregation_technologies, live]
timestamp: 2026-07-05T18:29:20.616Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](../overview.md) · [domain analytics overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Aggregation Technologies API provides a list of the most popular technologies used by websites alongside specifically designated target technologies, categories, or keywords. This endpoint allows businesses to discover technology stacks, market share data, and co-occurrence statistics for specific target segments.

### Endpoint Details
* **Method & URL:** `POST https://api.dataforseo.com/v3/domain_analytics/technologies/aggregation_technologies/live`
* **Content-Type:** `application/json` (UTF-8)

---

### Important Parameters

#### Required Parameters (At least one must be specified)
* **`group`** *(string)*: Target technology group ID (e.g., `"marketing"`).
* **`category`** *(string)*: Target technology category ID (e.g., `"crm"`).
* **`technology`** *(string)*: Target technology name (e.g., `"Salesforce"`).
* **`keyword`** *(string)*: Target keyword found within the domain’s meta keywords (e.g., `"seo"`).

#### Optional Parameters & Constraints
* **`mode`** *(string)*: Search mode rule. Supported: `as_is` (exact match) and `entry` (partial match). Default is `as_is`.
* **`filters`** *(array)*: Array of filtering criteria. Supports up to **8 filters maximum** using operators like `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`, `like`, `not_like`.
* **`order_by`** *(array)*: Results sorting rules (maximum 3 rules per request). Default is `["groups_count,desc","categories_count,desc","technologies_count,desc"]`.
* **`limit`** *(integer)*: Maximum number of returned technologies. Default: `100`; Maximum: `10000`.
* **`offset`** *(integer)*: Result offset index. Default: `0`; Maximum: `9999`.
* **`internal_list_limit`** *(integer)*: Combined limit for items with identical group/category/technology. Default: `10`; Range: `1` to `10000`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
