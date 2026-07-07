---
type: Concept
title: Content analysis - Summary - Live
description: Documentation for Content analysis - Summary - Live
resource: https://docs.dataforseo.com/v3/content_analysis/summary/live
tags: [content_analysis, summary, live]
timestamp: 2026-07-05T18:59:45.723Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint provides a structured overview of citation data, demographic details, and emotional sentiment metrics for a specified target keyword. It allows businesses to analyze content distribution, brand perception, and reach across different page types and geographic locations.

### Important Parameters & Constraints

*   **`keyword`** *(string, Required)*: The target keyword to pull citation data for (converted to lowercase). Exact phrases must be wrapped in escaped double quotes (`"\"exact phrase\""`).
*   **`page_type`** *(array of strings, Optional)*: Filters results by online channel types. Allowed values: `"ecommerce"`, `"news"`, `"blogs"`, `"message-boards"`, `"organization"`.
*   **`internal_list_limit`** *(integer, Optional)*: Limits the number of elements returned in nested response arrays like top domains or categories. Min: `1`, Max: `20`, Default: `1`.
*   **`positive_connotation_threshold`** *(float, Optional)*: The probability index threshold for positive sentiment filtering. Value range: `0` to `1`. Default: `0.4`.
*   **`initial_dataset_filters`** *(array, Optional)*: Advanced query filters with a maximum limit of **8 filters**. Supports logical operators (`and`, `or`) and comparison operators (e.g., `regex`, `like`, `not_in`).
*   **Rate Limits**: Maximum of **2000 API calls per minute** per account.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
