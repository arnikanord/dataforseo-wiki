---
type: Concept
title: Serp - Youtube - Video info - Live - Advanced
description: Documentation for Serp - Youtube - Video info - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/video_info/live/advanced
tags: [serp, youtube, video_info, live, advanced]
timestamp: 2026-07-05T17:44:34.921Z
---
<!-- AUTO:breadcrumbs -->
Up: [video info overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live YouTube Video Info Advanced API

The Live YouTube Video Info Advanced API provides real-time data from a specific YouTube video's watching page, including key content metrics, available streaming qualities, and detail-rich information about the publisher's channel. It allows users to programmatically extract search-optimized live metadata directly through a single, structured POST request.

---

### Important Request Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `video_id` | string | **Yes** | The unique identifier of the target YouTube video (e.g., `vQXvyV0zIP4`). |
| `location_code` | integer | **Conditional** | The search engine location code (e.g., `2840`). Required if `location_name` is omitted. |
| `location_name` | string | **Conditional** | The full name of the location (e.g., `United States`). Required if `location_code` is omitted. |
| `language_code` | string | **Conditional** | The search engine language code (e.g., `en`). Required if `language_name` is omitted. |
| `language_name` | string | **Conditional** | The full name of the language (e.g., `English`). Required if `language_code` is omitted. |
| `device` | string| No | The device type used for rendering. Allowed value: `desktop`. |
| `os` | string | No | The device operating system. Allowed values: `windows`, `macos` (default: `windows`). |

---

### Key Response Metrics

* **Video Metadata:** Title, description, publication date, video tags (`keywords`), category, total length (`duration_time_seconds`), and embedding settings.
* **Engagement Stats:** Live real-time views, comment counts, and like counts.
* **Channel Details:** Channel name, subscribers, ID, and channel logo URL.
* **Technical Details:** Video streaming resolutions (`streaming_quality` array detailing width, height, FPS, and bitrate) and properties of subtitles.

---

### Constraints

* **Rate Limits:** You can send up to 2,000 API calls per minute.
* **Payload Constraints:** Each Live SERP API request can contain only **one task** at a time.
* **Data Encoding:** All POST data must be payload-delivered in JSON format with UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
