---
type: Concept
title: Serp - Baidu - Organic - Task get - Html
description: Documentation for Serp - Baidu - Organic - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/baidu/organic/task_get/html
tags: [serp, baidu, organic, task_get, html]
timestamp: 2026-07-05T17:50:40.638Z
---
<!-- AUTO:breadcrumbs -->
Up: [baidu overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Get Baidu Organic HTML Results by ID

This API endpoint retrieves the raw HTML content of a Baidu Organic Search Engine Results Page (SERP) associated with a previously submitted task. It allows you to access and download the exact HTML structure of the search results for up to 7 days after the task's completion.

## HTTP Method and Endpoint
* **Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/serp/baidu/organic/task_get/html/$id`

## Parameter Constraints

* **`id`** (Path Parameter)
  * **Type:** `string` (UUID format)
  * **Description:** The unique task identifier returned when the task was initially created.
  * **Constraints:** Required; valid for up to 7 days after posting the task.

## Response Properties

* **`tasks`** (`array`): Contains information specific to the retrieved task.
  * **`result`** (`array`): Holds the execution data, including:
    * **`items`** (`array`): List of returned search engine result elements.
      * **`html`** (`string`): The raw HTML body of the scanned Baidu SERP.
      * **`page`** (`integer`): The serial number of the returned HTML page.
      * **`date`** (`string`): The timestamp when the page was crawled (UTC format).

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](advanced.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
