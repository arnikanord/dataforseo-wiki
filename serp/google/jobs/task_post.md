---
type: API Endpoint
title: Serp - Google - Jobs - Task post
description: Documentation for Serp - Google - Jobs - Task post
resource: https://docs.dataforseo.com/v3/serp/google/jobs/task_post
tags: [serp, google, jobs, task_post]
timestamp: 2026-07-05T17:26:20.628Z
---
<!-- AUTO:breadcrumbs -->
Up: [jobs overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint configures and sets tasks to retrieve localized SERP data from the Google Jobs search engine based on specific keywords. It returns a unique task identifier (`id`) that is used to fetch the structured job search results once processing is complete.

### Endpoint
* **HTTP Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/serp/google/jobs/task_post`
* **Authentication:** Basic Auth (using your DataForSEO credentials)

### Key Constraints
* **Content-Type:** Must be `application/json` encoded in UTF-8.
* **Rate Limits:** Maximum of 2,000 API calls per minute; each POST request must contain no more than 100 tasks within the payload array.
* **Keyword Constraints:** Maximum length of 700 characters representing a job title (e.g., `.net developer`). Special characters like `+` must be encoded as `%2B` and `%` as `%25`.

### Important Parameters

| Parameter | Type | Required / Optional | Description |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Required** | The target job title (e.g., `.net developer`). |
| `location_code` | integer | **Required*** | Location identifier (e.g., `2840` for US). *Not required if `location_name` is provided.* |
| `location_name` | string | **Required*** | Full location text (e.g., `London,England,United Kingdom`). *Not required if `location_code` is provided.* |
| `language_code` | string | **Required*** | Language identifier (e.g., `en`). *Not required if `language_name` is provided.* |
| `language_name` | string | **Required*** | Full search language name (e.g., `English`). *Not required if `language_code` is provided.* |
| `depth` | integer | Optional | Depth of results returned (Default: `10`, Max: `200`). Billing is charged per 10 results. |
| `pingback_url` | string | Optional | Webhook URL triggered via a `GET` request upon task completion. |
| `postback_url` | string | Optional | Webhook URL for receiving compressed (`gzip`) payload results via `POST`. |
| `postback_data` | string| **Required*** | Format of POST data. Required only if `postback_url` is used. Valid values: `regular`, `advanced`, `html`. |
| `location_radius`| string | Optional | Radius in km to restrict results (Max: `300`). |
| `employment_type`| array | Optional | Limit results by contract types: `fulltime`, `partime`, `contractor`, `intern`. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
