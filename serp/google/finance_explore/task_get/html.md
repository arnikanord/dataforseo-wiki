---
type: Concept
title: Serp - Google - Finance explore - Task get - Html
description: Documentation for Serp - Google - Finance explore - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/finance_explore/task_get/html
tags: [serp, google, finance_explore, task_get, html]
timestamp: 2026-07-05T17:35:06.319Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance explore overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Get Google Finance Explore HTML Results

This API endpoint retrieves the raw HTML page results of a previously completed Google Finance Explore task using its unique system identifier. The HTML result is stored and remains accessible for retrieval free of charge for up to 7 days after the task is posted.

## HTTP Request

`GET https://api.dataforseo.com/v3/serp/google/finance_explore/task_get/html/$id`

## Key Parameters & Constraints

### Path Parameters
* **`id`** *(string, required)*: The unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format, returned when the task was initially created.

### Key Response Fields
* **`tasks.[].result.[].items.[].html`** *(string)*: The raw HTML content of the scanned Google Finance Explore search engine results page (SERP).
* **`tasks.[].result.[].items.[].date`** *(string)*: The timestamp when the HTML page was scanned, formatted in UTC (`yyyy-mm-dd hh-mm-ss +00:00`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
