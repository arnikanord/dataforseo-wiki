---
type: Concept
title: Content analysis - Filters
description: Documentation for Content analysis - Filters
resource: https://docs.dataforseo.com/v3/content_analysis/filters
tags: [content_analysis, filters]
timestamp: 2026-07-05T18:58:35.847Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Content Analysis API Filters

This API provides the full list of parameters and available filters allowed for refining data returned by the Content Analysis API endpoints. Using this GET endpoint, developers can programmatically retrieve valid filtering parameters sorted by their compatible endpoints without incurring any search costs.

---

### Important Parameters & Constraints

*   **`filters`** *(array, optional)*: An array containing the filter criteria structured as `[filtered_field, filter_operator, filter_value]`.
    *   **Maximum Limit**: You can apply a maximum of **8 filters** simultaneously.
    *   **Logical Operators**: If multiple filters are applied, they must be joined with logical string operators (`"and"` or `"or"`).
*   **`filtered_field`** *(string)*: The target field path of the results schema being evaluated (e.g., `"domain_rank"`, `"content_info.title"`).
*   **`filter_operator`** *(string)*: Defines the comparison logic based on data type:
    *   **Numeric (`num`)**: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`.
    *   **String (`str`)**: `like`, `not_like`, `=`, `<>`, `regex`, `not_regex`, `in`, `not_in`, `match`, `not_match`.
    *   **Regex Limit**: The maximum limit for characters within `regex` and `not_regex` is **1000 characters**.
    *   **Arrays (`array.str` / `array.num`)**: `has`, `has_not`.
    *   **Timestamp (`time`)**: `<`, `>` (Must use the format `"yyyy-mm-dd hh-mm-ss +00:00"`).
*   **`filter_value`** *(variable)*: The value against which the field is filtered, matching the target field's data type. If using `in` or `not_in` operators, this value must be passed as an array (e.g., `["domain_rank", "in", [100, 500]]`).
