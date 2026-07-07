---
type: Concept
title: Serp - Google - News - Task get - Html
description: Documentation for Serp - Google - News - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/news/task_get/html
tags: [serp, google, news, task_get, html]
timestamp: 2026-07-05T17:20:20.517Z
---
<!-- AUTO:breadcrumbs -->
Up: [news overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This API endpoint retrieves the raw HTML results of a previously requested Google News SERP task by its unique identifier. Users can fetch the generated HTML content at no additional cost for up to 7 days after the task has been posted.

### Endpoint Details
* **Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/serp/google/news/task_get/html/$id`
* **Headers:** 
  * `Authorization: Basic [credentials]`
  * `Content-Type: application/json`

### Important Parameters

#### Request Parameters
| Parameter | Type | Required | Description | Constraints |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | Yes | The unique task identifier originally returned when creating the task. | Must be in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format. |

#### Key Response Parameters
| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks[].result[].items[].html` | string | The retrieved raw HTML content of the target Google News search engine results page. |
| `tasks[].result[].items[].date` | string | The UTC date and time when the HTML page was crawled and scanned (`yyyy-mm-dd hh-mm-ss +00:00`). |

### Key Constraints
* **Availability Window:** Task results are only stored and retrievable for **7 days** after the task has been initiated.
* **Pricing Model:** There is no charge for querying this endpoint; you are only charged during the initial POST request that created the task.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
