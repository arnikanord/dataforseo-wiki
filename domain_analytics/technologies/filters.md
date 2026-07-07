---
type: Concept
title: Domain analytics - Technologies - Filters
description: Documentation for Domain analytics - Technologies - Filters
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/filters
tags: [domain_analytics, technologies, filters]
timestamp: 2026-07-05T18:28:20.711Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](overview.md) · [domain analytics overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description

The Domain Analytics Technologies Available Filters API provides a complete list of parameters, operators, and fields used to filter results in Domain Analytics Technologies endpoints. This utility helper allows you to dynamically retrieve compatibility rules for constructing multi-parameter filter queries without incurring any API charges.

---

### Important Parameters & Filters

| Field Name | Type | Description | Supported Operators / Formats |
| :--- | :--- | :--- | :--- |
| `filters` | Array | Root array containing target filtration parameters. Max **8 filters** per request. | Contains nested conditions and logical operators: `["and", "or"]` |
| `domain_rank` | Number | Backlink rank score of the domain. | `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in` |
| `domain` | String | Target domain name. *(Supported **only** in the Domains by HTML Terms endpoint)* | `=`, `<>`, `like`, `not_like` *(Supports `%` wildcard)* |
| `last_visited` | String | Most recent timestamp of the domain crawl. | `<`, `>` *(Format: `yyyy-mm-dd hh-mm-ss +00:00`)* |
| `country_iso_code` | String | Domain country code representation. | `=`, `<>`, `like`, `not_like` |
| `language_code` | String | Primary domain language. | `=`, `<>`, `like`, `not_like` |
| `content_language_code` | String | Primary content language. | `=`, `<>`, `like`, `not_like` |

---

### Constraints & Syntax Rules

* **Maximum Filters**: A single API request can bundle a maximum of **8 unique filters**.
* **Logical Operators**: If multiple filters are supplied, they must be separated by string operators `"and"` or `"or"` (e.g., `[["domain_rank", ">", 800], "and", ["country_iso_code", "=", "US"]]`).
* **Regex Compatibility**: `regex` and `not_regex` operators are processed using the [Google RE2 syntax](https://github.com/google/re2/wiki/Syntax).
* **Array Arguments**: When using the `in` or `not_in` operators, the `filter_value` must be formatted as a JSON array (e.g., `["domain_rank", "in", [100, 500]]`).
