---
type: Concept
title: Serp - Google - Ads search - Task get - Advanced
description: Documentation for Serp - Google - Ads search - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/ads_search/task_get/advanced
tags: [serp, google, ads_search, task_get, advanced]
timestamp: 2026-07-05T17:33:58.715Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads search overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves detailed search results for a specific Google Ads Search task using its unique task identifier. It returns comprehensive Google Ads SERP data, including advertiser details, creative formats, and ad performance history metrics.

### Method and Endpoint
* **Method:** `GET`
* **Endpoint:** `https://api.dataforseo.com/v3/serp/google/ads_search/task_get/advanced/$id`

### Key Request Parameters

| Parameter | Type | Required / Optional | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | **Required** (Path parameter) | Must be a valid UUID | The unique task identifier returned when the task was initially created. |

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks.result` | array | Contains the list of results associated with the task, including keywords, location, language, and search engine details. |
| `tasks.result[*].items` | array | Array of ads retrieved from the SERP. Contains details such as `advertiser_id`, `creative_id`, `verified` status, `format` (text, image, video), and preview assets. |
| `tasks.result[*].items[*].first_shown` | string | The UTC timestamp indicating when the advertisement was first observed online. |
| `tasks.result[*].items[*].last_shown` | string | The UTC timestamp indicating the most recent time the advertisement was detected. |

### Constraints & Rules
* **Storage Limit:** Results can only be requested and retrieved for up to **30 days** after the task has been successfully posted.
* **Sandbox Support:** Free testing is available without charge by using the sandbox URL with a dummy UUID (`00000000-0000-0000-0000-000000000000`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
