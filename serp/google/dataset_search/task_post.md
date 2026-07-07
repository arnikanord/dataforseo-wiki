---
type: API Endpoint
title: Serp - Google - Dataset search - Task post
description: Documentation for Serp - Google - Dataset search - Task post
resource: https://docs.dataforseo.com/v3/serp/google/dataset_search/task_post
tags: [serp, google, dataset_search, task_post]
timestamp: 2026-07-05T17:28:55.912Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset search overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Dataset Search API allows users to set tasks to retrieve the top 20 search engine results from Google Dataset Search based on a specified keyword. Results can be configured with optional filtering parameters and delivered asynchronously via pingback or postback URLs.

### Important Constraints
- **Payload Limits:** Maximum of 100 tasks per POST request and up to 2,000 API calls per minute.
- **Keyword Constraints:** The `keyword` field is required and supports a maximum of 700 characters. 
- **Postback Requirement:** If `postback_url` is specified, `postback_data` must also be provided with the value `"advanced"`.
- **Response Timeout:** Destination servers for pingbacks/postbacks must respond within 10 seconds to avoid connection timeout and task relegation to the "Tasks Ready" list.

### Key Parameters

#### Required Parameters
- `keyword` *(string)*: The search term (up to 700 characters). Special characters must be properly encoded (e.g., space as `+` or `%20`, and `%` as `%25`).
- `postback_data` *(string)*: Required only if `postback_url` is used. Must be set to `"advanced"`.

#### Optional Parameters
- `depth` *(integer)*: Parsing depth of results. Default is `20`; maximum is `700`.
- `priority` *(integer)*: Task execution priority. `1` for normal (default), `2` for high (incurs additional charges).
- `last_updated` *(string)*: Filters datasets by last update time. Accepted values: `1m`, `1y`, `3y`.
- `file_formats` *(array)*: Filters by dataset format (e.g., `["archive", "image", "document", "tabular"]`).
- `usage_rights` *(string)*: Filters by license rights. Accepted values: `commercial`, `noncommercial`.
- `is_free` *(boolean)*: Filters for free datasets (`true`) or paid datasets (`false`).
- `topics` *(array)*: Filters by subject area (e.g., `["natural_sciences", "computer"]`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
