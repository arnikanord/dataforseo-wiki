---
type: Concept
title: Serp - Google - Dataset info - Live - Advanced
description: Documentation for Serp - Google - Dataset info - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/dataset_info/live/advanced
tags: [serp, google, dataset_info, live, advanced]
timestamp: 2026-07-05T17:31:07.930Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset info overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live Google Dataset Info Advanced

The Live Google Dataset Info API retrieves real-time metadata and structured details for a specific Google Dataset. It returns valuable dataset characteristics directly from the page, including the publishers, file formats, authors, licenses, and textual descriptions.

#### Required Parameter
*   `dataset_id` (string): The unique identifier of the dataset (e.g., `L2cvMTFqbl85ZHN6MQ==`), which can be extracted from the dataset's URL or Google Dataset Search API results.

#### Optional Parameters and Constraints
*   `language_code` (string): The search engine language code (e.g., `en`). Cannot be used simultaneously with `language_name`.
*   `language_name` (string): The full name of the search engine language (e.g., `English`). Cannot be used simultaneously with `language_code`.
*   `device` (string): Limits results to a specific device type. Allowed value: `desktop`.
*   `os` (string): Specifies the device operating system. Allowed values: `windows`, `macos` (default is `windows`).
*   `tag` (string): An optional, user-defined task identifier with a limit of 255 characters.
*   **API Constraints**: All requests must use the POST method in JSON format (UTF-8). Users are limited to a maximum of 2,000 API calls per minute, and each individual request can contain only one task.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
