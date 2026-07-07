---
type: Concept
title: Serp - Naver - Organic - Task get - Html
description: Documentation for Serp - Naver - Organic - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/naver/organic/task_get/html
tags: [serp, naver, organic, task_get, html]
timestamp: 2026-07-05T17:56:45.527Z
---
<!-- AUTO:breadcrumbs -->
Up: [naver overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Naver Organic HTML Results API

This API endpoint retrieves the raw HTML content of a Naver Search Engine Results Page (SERP) that was scanned as part of a previously created task. Results are stored in the system and remain accessible for retrieval via this endpoint at no additional cost for 7 days after the task is posted.

## Endpoint

**Method:** `GET`  
**URL:** `https://api.dataforseo.com/v3/serp/naver/organic/task_get/html/$id`

## Request Parameters

| Parameter | Type | Required / Optional | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | String | **Required** (Path Parameter) | Must be a valid **UUID** | The unique task identifier returned when the task was initially posted. |

## Key Response Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `status_code` | Integer | General status code of the API response (e.g., `20000` for success). |
| `tasks` | Array | Contains information specific to the task request. |
| `tasks[].result` | Array | Contains processing metadata and the target payload array. |
| `tasks[].result[].items` | Array | Contains the elements retrieved from the Naver SERP. |
| `tasks[].result[].items[].html` | String | The raw HTML content of the scanned Naver SERP page. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
