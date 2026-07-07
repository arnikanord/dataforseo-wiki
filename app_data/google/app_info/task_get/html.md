---
type: Concept
title: App data - Google - App info - Task get - Html
description: Documentation for App data - Google - App info - Task get - Html
resource: https://docs.dataforseo.com/v3/app_data/google/app_info/task_get/html
tags: [app_data, google, app_info, task_get, html]
timestamp: 2026-07-05T19:13:15.303Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Get Google App Info HTML Results API retrieves raw HTML-formatted scraped data for specific Google Play apps using a pre-existing task identifier. This endpoint allows search engine Optimization (SEO) and app intelligence tools to programmatically extract unscraped, raw source documents for deep parsing.

### Key Parameters

*   **`id`** *(Path Parameter, string, Required)*: A unique task identifier in UUID format. This ID points to a completed task and can be used to pull HTML results at any time within 7 days of posting.

### Constraints and Properties

*   **Temporal Availability**: Scraped task data remains available on the system for a maximum of 7 days following successful posting.
*   **Response Structure**: Results are packed inside a nested `tasks.result.items` JSON array, which contains the raw HTML webpage content in string format under the `html` field.
*   **Authentication Required**: Must authenticate using Basic Access Authentication with credentials provided via the DataForSEO API account portal.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
