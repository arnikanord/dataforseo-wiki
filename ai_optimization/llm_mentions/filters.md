---
type: Concept
title: Ai optimization - Llm mentions - Filters
description: Documentation for Ai optimization - Llm mentions - Filters
resource: https://docs.dataforseo.com/v3/ai_optimization/llm_mentions/filters
tags: [ai_optimization, llm_mentions, filters]
timestamp: 2026-07-05T17:57:55.834Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai optimization overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### LLM Mentions Filters List API

The LLM Mentions Filters List API provides a comprehensive list of parameters and conditions used to filter data retrieved from the DataForSEO AI Optimization LLM Mentions API. It allows developers to construct structured logical queries to refine target results based on key parameters such as platform, search volume, language, and timestamps.

#### Important Parameters

* **`filters`** *(array, optional)*: An array containing up to 8 filtering conditions constructed as `[$parameter_field, $filter_operator, $filter_value]`.
* **`$parameter_field`** *(string, required if filter applied)*: The target result field to filter. Supported fields: `platform`, `location_code`, `language_code`, `ai_search_volume`, `first_response_at`, and `last_response_at`.
* **`$filter_operator`** *(string, required if filter applied)*: The comparison operator. Supports standard mathematical operators (`<`, `>`, `=`, etc.) for numbers, text-matching operators (`match`, `like`, `regex`, `in`) for strings, and comparison operators for UTC-formatted timestamps.
* **`$filter_value`** *(num/str/bool/time, required if filter applied)*: The value to compare against. It must be provided as an array when used with `in` or `not_in` operators.

#### Constraints

* **Maximum Filter Limit**: A request can contain a maximum of 8 filters combined with logical `and` or `or` operators.
* **Regular Expression String Limit**: The maximum length of a regular expression specified in `regex` or `not_regex` operators is **1000 characters**.
* **Sorting Restrictions**: Field types categorized as `array.str` and `array.num` cannot be used as sorting rules in the `order_by` parameter.
* **Timestamp Format**: All time-based filter values must strictly use the UTC format: `"yyyy-mm-dd hh-mm-ss +00:00"`.
