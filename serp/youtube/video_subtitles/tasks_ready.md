---
type: API Endpoint
title: Serp - Youtube - Video subtitles - Tasks ready
description: Documentation for Serp - Youtube - Video subtitles - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/youtube/video_subtitles/tasks_ready
tags: [serp, youtube, video_subtitles, tasks_ready]
timestamp: 2026-07-05T17:46:40.813Z
---
<!-- AUTO:breadcrumbs -->
Up: [video subtitles overview](overview.md) · [youtube overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a list of completed Youtube Video Subtitles tasks (and general SERP tasks) that have not yet been collected. It is designed for standard integration methods that do not use postbacks, helping you retrieve task IDs so you can subsequently download the full results.

### Endpoint URLs
*   **Specific Endpoint:** `GET https://api.dataforseo.com/v3/serp/youtube/video_subtitles/tasks_ready`
*   **Search Engine Generic:** `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready`
*   **SERP Generic:** `GET https://api.dataforseo.com/v3/serp/tasks_ready`

### Constraints & Limitations
*   **Rate Limit:** Maximum of **20 API calls per minute**.
*   **Payload Size:** Returns up to **1,000 completed tasks** per API call.
*   **Data Retention:** Tasks are available for collection for **3 days** after completion. Completed tasks are removed from this queue once they are collected.
*   **Postback Exception:** Tasks with a specified `postback_url` will not appear in this list unless the postback request to your server fails (returning an HTTP status code `< 200` or `> 300`).

### Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `status_code` | integer | General status code of the api response (e.g., `20000` for success). |
| `tasks_count` | integer | The total number of tasks returned in the `tasks` array. |
| `tasks` | array | Contains metadata and status of the current request. |
| `tasks[].result` | array | Contains the list of completed task metadata. |
| `tasks[].result[].id` | string (UUID) | The unique identifier of the completed task needed to retrieve results. |
| `tasks[].result[].endpoint_regular` | string / null | URL path for collecting the results of a SERP Regular task. |
| `tasks[].result[].endpoint_advanced` | string / null | URL path for collecting the results of a SERP Advanced task. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
