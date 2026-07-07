---
type: API Endpoint
title: Serp - Google - Ads advertisers - Tasks ready
description: Documentation for Serp - Google - Ads advertisers - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/google/ads_advertisers/tasks_ready
tags: [serp, google, ads_advertisers, tasks_ready]
timestamp: 2026-07-05T17:32:06.312Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads advertisers overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of completed, uncollected SERP API task IDs for Google Ads Advertisers. It is designed to facilitate results collection for users utilizing the Standard API response method without configured postbacks.

---

### Endpoints
* **Google Ads Advertisers specific:** `GET https://api.dataforseo.com/v3/serp/google/ads_advertisers/tasks_ready`
* **Search engine specific (dynamic):** `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready`
* **General SERP API:** `GET https://api.dataforseo.com/v3/serp/tasks_ready`

---

### Constraints & Limitations
* **Rate Limits:** Maximum of **20 API calls per minute**.
* **Task Limit:** Returns up to **1000 tasks** completed within the last **3 days** per API call.
* **Retention:** Tasks are automatically removed from the list once collected or after 3 days.
* **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the callback delivery fails (i.e., your server responds with an HTTP status code `< 200` or `> 300`).

---

### Key Parameter (Path URL)

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `$se` | string | Optional | Search engine path variable (e.g., `google`, `bing`) used to filter completed tasks by search provider. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
