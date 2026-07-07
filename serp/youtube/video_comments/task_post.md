---
type: API Endpoint
title: Serp - Youtube - Video comments - Task post
description: Documentation for Serp - Youtube - Video comments - Task post
resource: https://docs.dataforseo.com/v3/serp/youtube/video_comments/task_post
tags: [serp, youtube, video_comments, task_post]
timestamp: 2026-07-05T17:47:46.117Z
---
<!-- AUTO:breadcrumbs -->
Up: [video comments overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The YouTube Comments Tasks API allows users to programmatically schedule tasks to retrieve top comments, author info, and metrics for a specific YouTube video. The API returns results through an asynchronous workflow, delivering data via a unique task ID, pingback, or postback.

---

### Core Endpoint & Transmission
* **HTTP Method & URL:** `POST https://api.dataforseo.com/v3/serp/youtube/video_comments/task_post`
* **Data Format:** JSON (UTF-8 encoding)

---

### Major Constraints & Limits
* **Rate Limits:** Maximum of 2,000 API calls per minute.
* **Payload Limit:** Maximum of 100 tasks per individual POST request (additional tasks trigger error `40006`).
* **Timeout Limit:** Postback/pingback server endpoints must respond within 10 seconds to avoid connection timeouts.

---

### Key Parameters

#### Required Parameters
* **`video_id`** (string): The unique identifier of the YouTube video (e.g., `vQXvyV0zIP4`).
* **`location_code`** or **`location_name`** (integer/string): The target search engine location (e.g., `2840` or `"United States"`).
* **`language_code`** or **`language_name`** (string): The target search engine language (e.g., `"en"` or `"English"`).
* **`postback_data`** (string): Required *only* if `postback_url` is used. Must be set to `"advanced"`.

#### Optional Parameters
* **`depth`** (integer): Number of comments to parse. Defaults to `20` with a maximum limit of `700`. *(Note: Charges apply per batch of 20 results)*.
* **`priority`** (integer): Task execution speed. `1` for normal priority (default), `2` for high priority (additional charges apply).
* **`pingback_url`** (string): The URL for GET notifications upon task completion. 
* **`postback_url`** (string): The URL to receive the compressed (`gzip`) JSON task results via POST.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
