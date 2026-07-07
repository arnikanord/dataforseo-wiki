---
type: Concept
title: Serp - Google - Ai mode - Task get - Html
description: Documentation for Serp - Google - Ai mode - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/ai_mode/task_get/html
tags: [serp, google, ai_mode, task_get, html]
timestamp: 2026-07-05T17:15:45.917Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai mode overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This endpoint retrieves the HTML results of a previously initiated Google AI Mode SERP scraping task. Users are charged only for the creation of the task, and the parsed HTML output can be fetched for free at any time within 7 days of task completion.

### Endpoint Details
* **Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/serp/google/ai_mode/task_get/html/$id`

### Key Parameters and Constraints

| Parameter | Location | Type | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `id` | Path | string | **Required.** The unique task identifier returned upon task creation, formatted as a standard [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) (e.g., `02261816-2027-0066-0000-c27d02864073`). |

### Core Response Fields (Result Object)
* **`tasks.[].result.[].items.[].html`** (string): The raw HTML content of the scanned Google search engine results page.
* **`tasks.[].result.[].items.[].page`** (integer): The serial number of the returned HTML page.
* **`tasks.[].result.[].datetime`** (string): The date and time when the result was received, formatted in UTC (`yyyy-mm-dd hh-mm-ss +00:00`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
