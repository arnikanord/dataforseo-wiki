---
type: Concept
title: Dataforseo labs - Filters
description: Documentation for Dataforseo labs - Filters
resource: https://docs.dataforseo.com/v3/dataforseo_labs/filters
tags: [dataforseo_labs, filters]
timestamp: 2026-07-05T18:32:46.604Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This API provides the structure and specifications for using data filtering parameters within the DataForSEO Labs API endpoints. It allows users to refine API output by applying up to 8 logical filter conditions based on specific parameters, operators, and item types.

---

### Important Parameters

* **`filters`** (array, optional): An array containing filtering conditions. Individual conditions are structured as `[parameter_field, filter_operator, filter_value]`.
* **`order_by`** (array, optional): Specifies the sorting rules for the response. Note that `array.str` and `array.num` field types cannot be used as sorting rules.
* **`$filter_operator`** (string, required if filter is applied): The logical comparison operator. Supported operators depend on data type:
  * **`num` (Numeric)**: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`
  * **`str` (String)**: `=`, `<>`, `match`, `not_match`, `like`, `not_like`, `ilike`, `not_ilike`, `in`, `not_in`, `regex`, `not_regex`
  * **`array.str` / `array.num`**: `has`, `has_not`
  * **`bool` (Boolean)**: `=`, `<>`
  * **`time`**: `<`, `>` (format: `"yyyy-mm-dd hh-mm-ss +00:00"`)
* **`$filter_value`** (string/number/boolean/array, required if filter is applied): The value against which target fields are compared.

---

### Constraints

* **Maximum Filter Count**: A maximum of **8 filters** can be applied simultaneously per task.
* **Logical Connection**: Multiple filters must receive an explicit logical operator (`and`, `or`) positioned between them.
* **Ordering Limits**: Fields of types `array.str` and `array.num` **cannot** be used in `order_by` sorting rules.
* **Regular Expressions**: When using `regex` or `not_regex` operators, the regular expression syntax must conform to **RE2** format and is limited to a maximum length of **1000 characters**.
* **Type Matching**: In comparative filters (cross-referencing two fields), the data types of both target fields must be identical (`bool`, `num`, `str`, or `time`).
