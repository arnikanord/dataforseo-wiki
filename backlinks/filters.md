---
type: Concept
title: Backlinks - Filters
description: Documentation for Backlinks - Filters
resource: https://docs.dataforseo.com/v3/backlinks/filters
tags: [backlinks, filters]
timestamp: 2026-07-05T18:52:55.611Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Backlinks and Page Intersection Filtering API

This API provides filtering capabilities for Backlinks and Page Intersection endpoints, permitting users to slice crawl data using fields like domain metrics, link attributes, and page status codes. Multiple filter parameters can be combined using logical operators to isolate specific sets of backlink metadata.

---

### Important Constraints
*   **Max Filters:** You can apply a maximum of **8 filters** at once.
*   **Logical Operators:** Array groups with more than one filter must be separated by either `"and"` or `"or"` logical operators.
*   **Regex Character Limit:** Regular expressions used with `regex` / `not_regex` operators are checked against RE2 syntax and are capped at a maximum of **1000 characters**.
*   **Time Format:** Fields expecting a `time` datatype must be formatted strictly in ISO 8601: `"yyyy-mm-dd hh-mm-ss +00:00"` (e.g., `"2021-01-29 15:02:37 +00:00"`).
*   **$key Variable Notation:** For Page Intersection queries, the `$key` prefix must represent the 1-based sequence index (e.g., `1`, `2`) of the target specified in your POST request payload `targets` array.

---

### Key Parameters

| Parameter | Type | Required / Constraints | Description |
| :--- | :--- | :--- | :--- |
| `filters` | `array` | Optional | Nested array structured as `[filtered_field, filter_operator, filter_value]`. |
| `filtered_field` | `string` | Required within filter | Field names to isolate (e.g. `domain_from`, `rank`, `item_type`, `$key.domain_to`). |
| `filter_operator` | `string` | Required within filter | Supported operators categorized by type:<br>- **bool:** `=`, `<>`<br>- **num/time:** `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`<br>- **str:** `match`, `not_match`, `like`, `not_like`, `ilike`, `not_ilike`, `in`, `not_in`, `=`, `<>`, `regex`, `not_regex`<br>- **array:** `has`, `has_not` |
| `filter_value` | `mixed` | Required within filter | The matching value matching the field datatype. Arrays are required for `in` and `not_in` operators. |
