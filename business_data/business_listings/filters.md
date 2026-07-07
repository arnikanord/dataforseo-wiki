---
type: Concept
title: Business data - Business listings - Filters
description: Documentation for Business data - Business listings - Filters
resource: https://docs.dataforseo.com/v3/business_data/business_listings/filters
tags: [business_data, business_listings, filters]
timestamp: 2026-07-05T19:19:25.411Z
---
<!-- AUTO:breadcrumbs -->
Up: [business listings overview](overview.md) · [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Filters for Business Listings API

The Filters for Business Listings API allows users to query and retrieve a complete list of valid filtration parameters that can be applied to the DataForSEO Business Listings endpoint. This helper API operates on a free-of-charge basis, enabling developers to build precise and error-free search queries.

## Endpoint
**GET** `https://api.dataforseo.com/v3/business_data/business_listings/available_filters`

---

## Important Parameters

When applying filters to the Business Listings API, query conditions are structured in the following format:
`["$results_array.$parameter_field", "$filter_operator", "$filter_value"]`

- **`filters`** *(array, optional)*: An array containing the filter criteria rules. You can apply a maximum of **8 filters** simultaneously, chained using logical `and` or `or` operators.
- **`$results_array`** *(string, optional)*: Specifies the nested target array for filtering. Supported values include `address_info` and `rating`.
- **`$parameter_field`** *(string, required)*: The target field inside the result object to filter by (e.g., `rating.value`).
- **`$filter_operator`** *(string, required)*: The operator defining the valuation logic:
  - **Boolean**: `=`, `<>`
  - **Numeric**: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`
  - **String**: `=`, `<>`, `like`, `not_like`, `ilike`, `not_ilike`, `in`, `not_in`, `regex`, `not_regex`, `match`, `not_match`
  - **String Array**: `has`, `has_not`
  - **Time**: `<`, `>` (format: `yyyy-mm-dd hh-mm-ss +00:00`)
- **`$filter_value`** *(num/str/bool/array, required)*: The comparison values matching the type specified by the operator.

---

## Constraints

- **Filter Limit**: A maximum of **8 individual filters** can be submitted per request.
- **Delimiter Syntax**: Explicitly use a period `.` to separate nested arrays and commas `,` to separate filter expression segments.
- **Regular Expressions**: Operators `regex` and `not_regex` must adhere to RE2 syntax and are capped at a maximum of **1000 characters**.
- **Wildcard String Matches**: The `like` and `not_like` operators strictly require the percent `%` wildcard character to execute partial matching.
