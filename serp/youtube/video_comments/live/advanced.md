---
type: Concept
title: Serp - Youtube - Video comments - Live - Advanced
description: Documentation for Serp - Youtube - Video comments - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/video_comments/live/advanced
tags: [serp, youtube, video_comments, live, advanced]
timestamp: 2026-07-05T17:48:35.418Z
---
<!-- AUTO:breadcrumbs -->
Up: [video comments overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live YouTube Comments Advanced API

This API provides real-time data on YouTube video comments for a specified video. It retrieves top comments along with author information, publication dates, and key engagement metrics like likes and replies.

---

### Important Parameters

#### Required Parameters
*   `video_id` (string): The unique identifier of the target YouTube video (e.g., `vQXvyV0zIP4`).
*   `location_name` (string) OR `location_code` (integer): The search engine location metadata. One of these fields is required.
*   `language_name` (string) OR `language_code` (string): The search engine language metadata. One of these fields is required (e.g., `en`).

#### Optional Parameters
*   `depth` (integer): The parsing depth for the number of results returned in the SERP. Default is `20`; maximum value is `200`.
*   `device` (string): Type of device to emulate. The only supported value is `desktop`.
*   `os` (string): Operating system used for retrieving data. Allowed values: `windows` (default), `macos`.
*   `tag` (string): Custom identifier for tracking and matching results (maximum 255 characters).

---

### Constraints

*   **Format**: Requests must be sent in JSON format (UTF-8 encoded) via POST payload.
*   **Rate Limits**: Up to 2,000 API calls per minute are allowed.
*   **Batch Constraint**: Each Live SERP API request can contain only one task in the array.
*   **Pricing**: Standard billing applies per SERP containing up to 20 results; setting a `depth` larger than 20 may result in additional charges proportional to the extra results retrieved.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
