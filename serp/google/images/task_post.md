---
type: API Endpoint
title: Serp - Google - Images - Task post
description: Documentation for Serp - Google - Images - Task post
resource: https://docs.dataforseo.com/v3/serp/google/images/task_post
tags: [serp, google, images, task_post]
timestamp: 2026-07-05T17:22:50.719Z
---
<!-- AUTO:breadcrumbs -->
Up: [images overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to set up tasks to retrieve the top Google Images search engine results pages (SERPs) tailored to specific target geographic locations and language settings. Users submit search queries inside a JSON payload and can retrieve the completed image results later using a task ID or automatically receive them via postback and pingback URLs.

---

### Important Parameters

#### Requester & Criteria Parameters
* **`keyword`** (string) | *Required*  
  The search term query up to 700 characters. Specific advanced operators (e.g., `site:`, `filetype:`) are supported but will multiply the task cost by 5.
* **`location_code`** (integer) OR **`location_name`** (string) OR **`location_coordinate`** (string) | *Required*  
  Determines the search target location. You must supply exactly one of these identifiers. Coordinate format must follow `"latitude,longitude,radius"`.
* **`language_code`** (string) OR **`language_name`** (string) | *Required*  
  The language setting for the search engine results. You must supply exactly one of these fields.

#### Configuration & Delivery Parameters
* **`depth`** (integer) | *Optional*  
  The total number of required image results. The default value is `100` and the maximum is `700`.
* **`postback_url`** (string) | *Optional*  
  The target URL where DataForSEO will send compression-zipped (`gzip`) JSON task results immediately upon completion.
* **`postback_data`** (string) | *Required if `postback_url` is set*  
  Specifies the payload type sent to your postback endpoint. Must be either `advanced` or `html`.

---

### API Constraints and Limits
* **Maximum Task Payload**: Up to 100 task objects can be sent in a single POST request. Tasks exceeding this limit will return a validation error (`40006`).
* **Rate Limits**: Users are restricted to a maximum of 2,000 API calls per minute.
* **Operating System Restriction**: This API only provides desktop SERP results; values for the optional `os` parameter are limited to `windows` and `macos`.
* **Timeout Limits**: Callback endpoints (pingback/postback) must respond within 10 seconds, otherwise, the connection is aborted and results move to the "Tasks Ready" queue.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
