---
type: API Endpoint
title: Keywords data - Google ads - Keywords for site - Tasks ready
description: Documentation for Keywords data - Google ads - Keywords for site - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_site/tasks_ready
tags: [keywords_data, google_ads, keywords_for_site, tasks_ready]
timestamp: 2026-07-05T18:11:25.833Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected task UUIDs for the 'Keywords For Site' Google Ads service when using the Standard method without a `postback_url`. Users can then use these IDs to retrieve the actual search results using the 'Task GET' endpoint.

### Important Parameters

#### Request Headers
* **`Authorization`** (string, Required): Basic authentication credentials (format: `Basic [base64Encoded_login:password]`).
* **`Content-Type`** (string, Required): Must be set to `application/json`.

#### Response Fields (JSON)
* **`tasks`** (array): Contains details of the completed tasks.
  * **`id`** (string): The unique task identifier in UUID format.
  * **`result`** (array): Core metadata of the completed task.
    * **`id`** (string): The specific task identifier to be used with the GET results endpoint.
    * **`endpoint`** (string): The exact API URL used to collect the final task results.

### Constraints & Limitations
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Task Storage:** Completed tasks remain on the ready list for a maximum of **3 days** (72 hours) and are removed once collected.
* **Volume Limits:** Returns up to **1000 tasks** per API call. If your workflow requires processing more than 1000 tasks per minute, you must use pingbacks/postbacks instead.
* **Postback Exclusion:** If a task was originally submitted with a `postback_url`, it will not appear on this list unless your server's postback handler failed (responded with an HTTP status code `< 200` or `> 300`).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
