---
type: API Endpoint
title: Serp - Google - Dataset info - Task post
description: Documentation for Serp - Google - Dataset info - Task post
resource: https://docs.dataforseo.com/v3/serp/google/dataset_info/task_post
tags: [serp, google, dataset_info, task_post]
timestamp: 2026-07-05T17:30:10.837Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset info overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Dataset Info API Description
The Google Dataset Info API allows users to create tasks to retrieve details such as content descriptions, authors, and license specifics for a given Google dataset page. Tasks are scheduled via POST requests and can be optimized using custom priority, device, language, and notifier webhooks.

### Key Constraints & Limits
*   **Rate Limits:** Up to 2,000 API calls per minute.
*   **Payload Limits:** A maximum of 100 tasks are allowed per single POST request payload. 
*   **Postback Target Timeout:** User callback servers must respond within 10 seconds to avoid connection termination.
*   **Tag Identifier:** Optional string tag limit is 255 characters.

### Important Request Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `dataset_id` | string | **Yes** | The unique identifier of the dataset (extracted from the dataset URL or search results, e.g., `L2cvMTFqbl85ZHN6MQ==`). |
| `postback_data` | string | **Yes\*** | Must be set to `advanced`. \*Required only if `postback_url` is defined. |
| `language_code` | string | No | Search engine language code (e.g., `en`). Alternative to `language_name`. |
| `priority` | integer | No | Task speed priority. `1` = Normal (default), `2` = High (extra charges apply). |
| `device` | string | No | Target device type. Supported value: `desktop`. |
| `pingback_url` | string | No | URL to receive a GET notification once the task is completed (supports `$id` and `$tag` placeholders). |
| `postback_url` | string | No | URL to receive a compressed `gzip` POST request containing dataset results (supports `$id` and `$tag` placeholders). |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
