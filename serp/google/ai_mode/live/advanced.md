---
type: Concept
title: Serp - Google - Ai mode - Live - Advanced
description: Documentation for Serp - Google - Ai mode - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/ai_mode/live/advanced
tags: [serp, google, ai_mode, live, advanced]
timestamp: 2026-07-05T17:16:00.621Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai mode overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google AI Mode SERP API retrieves real-time search results specifically from the AI Mode feature (such as AI Overviews) of Google Search. It delivers structured data on generated AI answers, referencing sources, shopping details, images, and videos in a single JSON response.

---

### Important Request Parameters

| Parameter | Type | Required | Description | Constraints / Default |
| :--- | :--- | :--- | :--- | :--- |
| `keyword` | string | **Yes** | The search query target. | Max 700 characters. Special characters like `%` and `+` must be encoded as `%25` and `%2B`. |
| `location_code` | integer | **Conditional** | Unique search engine location identifier. | Required if `location_name` or `location_coordinate` is not specified. |
| `location_name` | string | **Conditional** | Full name of the targeting search location. | Required if `location_code` or `location_coordinate` is not specified. |
| `location_coordinate` | string | **Conditional** | GPS coordinates of the target location. | Format: `"latitude,longitude,zoom"`. Max 7 decimal places. Required if `location_name`/`code` is not set. |
| `language_code` | string | **Conditional** | Search engine language code. | Required if `language_name` is not specified. |
| `device` | string | No | Device platform for the search. | `desktop` (default), `mobile`. |
| `calculate_rectangles`| boolean | No | Calculates exact pixel dimensions and screen positioning coordinates. | `false` (default). **Note:** Setting to `true` doubles the API call cost. |

---

### Key API Constraints & Info

- **Rate Limits:** Up to 2,000 API calls per minute.
- **Task Payload Limit:** Each Live SERP API POST request can contain **only one** task object in the payload array.
- **Geographic Availability:** AI Mode features depend entirely on regional Google availability (consult official Google Search documentation for active countries).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
