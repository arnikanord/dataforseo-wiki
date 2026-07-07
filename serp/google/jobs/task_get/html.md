---
type: Concept
title: Serp - Google - Jobs - Task get - Html
description: Documentation for Serp - Google - Jobs - Task get - Html
resource: https://docs.dataforseo.com/v3/serp/google/jobs/task_get/html
tags: [serp, google, jobs, task_get, html]
timestamp: 2026-07-05T17:27:00.517Z
---
<!-- AUTO:breadcrumbs -->
Up: [jobs overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the raw HTML results of a completed Google Jobs search task using its unique system identifier. Users only pay for creating the task, and the parsed HTML result payload remains accessible for free retrieval for up to 7 days.

---

### Endpoints and HTTP Method
- **Method:** `GET`
- **Path:** `https://api.dataforseo.com/v3/serp/google/jobs/task_get/html/$id`

---

### Important Parameters

#### Request Path Parameter
| Parameter | Type | Required | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | String | Yes | Must be a valid **UUID** format. | The unique identifier of the submitted task. Available for result retrieval within 7 days of posting. |

#### Key Response Parameters (`result.items[]`)
| Parameter | Type | Description |
| :--- | :--- | :--- |
| `page` | Integer | The sequential number of the returned HTML page. |
| `date` | String | Timestamp when the HTML page was scanned, formatted in UTC (`yyyy-mm-dd hh-mm-ss +00:00`). |
| `html` | String | The raw, unparsed HTML content of the Google Jobs search results page. |

---

### Constraints and Limits
- **Time Window:** Results can only be accessed within **7 days** of task creation.
- **Billing:** Requesting results via this GET endpoint is free of charge; costs are applied only at the stage of posting/submitting the task.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
