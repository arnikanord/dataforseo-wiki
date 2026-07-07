---
type: Concept
title: Appendix - Ai optimized response
description: Documentation for Appendix - Ai optimized response
resource: https://docs.dataforseo.com/v3/appendix/ai_optimized_response
tags: [appendix, ai_optimized_response]
timestamp: 2026-07-05T19:38:20.710Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO AI-optimized API response feature provides streamlined, lightweight JSON outputs engineered specifically for efficient LLM processing and AI application integration. By appending `.ai` to the end of any Live or Task GET endpoint URL, users receive a cropped response payload with reduced metadata and nested fields at no extra cost.

### Important Parameters & Dynamic Fields

*   `path` *(string, Required)*: The endpoint path (e.g., `serp/google/organic/live/regular`).
*   `id` *(string, Required for GET)*: The unique task identifier in UUID format used with Task GET endpoints.
*   `depth` / `limit` *(integer, Optional)*: Automatically defaults to `10` in endpoints supporting task-setting parameters.

### Constraints & Optimization Rules

*   **Service-level Metadata**: Redundant fields are removed; the response metadata is restricted to `id`, `status_code`, and `status_message`.
*   **Data Types**: Float values are rounded up to exactly the third decimal digit.
*   **Null and Empty Values**: The `items` array automatically omits fields that are empty, `null`, or `false`.
*   **Field Exclusions**: `position` and `xpath` fields are completely excluded from the payload.
*   **Simplified Format**: The `monthly_searches` object is flattened and returned in a key-value format (e.g., `{"YYYY-MM": value}`).
*   **Location Filtering**: Default `/locations.ai` requests return countries only; specific country codes must be appended (e.g., `locations/US.ai`) to obtain city-level data.
