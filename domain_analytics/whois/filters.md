---
type: Concept
title: Domain analytics - Whois - Filters
description: Documentation for Domain analytics - Whois - Filters
resource: https://docs.dataforseo.com/v3/domain_analytics/whois/filters
tags: [domain_analytics, whois, filters]
timestamp: 2026-07-05T18:31:40.517Z
---
<!-- AUTO:breadcrumbs -->
Up: [whois overview](overview.md) · [domain analytics overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Domain Analytics Whois API Filters

The Domain Analytics Whois API allows users to request the full list of available metrics and fields that can be used to filter target domain results. Filters are specified in an array format inside the request payload to refine search results based on domain attributes like registration status, creation date, and organic/paid performance metrics.

---

### API Endpoint

*   **HTTP Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/domain_analytics/whois/available_filters`
*   **Cost:** Free (Your account will not be charged for using this API)

---

### Filter Structure and Constraints

Filters are defined as an array of conditions in the following format:
`["$item_array.$results_array.$parameter_field", "$filter_operator", "$filter_value"]`

| Parameter / Constraint | Type | Rules & Constraints | Description |
| :--- | :--- | :--- | :--- |
| **`filters`** | Array | Optional. Maximum **8 filters** per request. | The parent array containing filter parameters and logical operators (`and`, `or`). |
| **`$parameter_field`** | String | Required if filters are applied. | The specific field you want to filter results by (e.g., `domain`, `tld`, `metrics.organic.etv`). |
| **`$filter_operator`** | String | Required if filters are applied. | Supported operators based on data type:<br>• **bool**: `=`, `<>`<br>• **num**: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`<br>• **str**: `=`, `<>`, `like`, `not_like`, `in`, `not_in`, `regex`, `not_regex`<br>• **array.str / array.num**: `has`, `has_not`<br>• **time**: `<`, `>` |
| **`$filter_value`** | Mixed | Required if filters are applied. Matches field type. | The threshold or comparison value. |

#### Specific Constraints & Format Rules:
*   **Date/Time format:** Must use `"yyyy-mm-dd hh-mm-ss +00:00"` (e.g., `"2021-02-15 01:00:00 +00:00"`).
*   **Regex Limit:** `regex` and `not_regex` operators are processed using RE2 syntax and have a maximum limit of **1000 characters**.
*   **Like Operator:** `like` and `not_like` operators require the `%` wildcard character (e.g., `["domain", "like", "%seo%"]`).
*   **Arrays:** If `in` or `not_in` is specified, `$filter_value` must be formatted as an array (e.g., `["metrics.organic.etv", "in", [10, 100]]`).

---

### Filter Examples

```json
[
  ["domain", "like", "%seo%"],
  ["expiration_datetime", ">", "2021-02-15 01:00:00 +00:00"],
  ["registered", "=", true],
  ["tld", "=", "com"],
  ["metrics.organic.etv", ">", 100]
]
```
