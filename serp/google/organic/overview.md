---
type: Concept
title: Serp - Google - Organic - Overview
description: Documentation for Serp - Google - Organic - Overview
resource: https://docs.dataforseo.com/v3/serp/google/organic/overview
tags: [serp, google, organic, overview]
timestamp: 2026-07-05T17:12:01.509Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Organic SERP API provides highly accurate, localized search engine results pages (SERPs) by emulating specific locations, languages, search engines, and devices while ignoring personalized user search history. It supports real-time data retrieval via the Live method or cost-effective asynchronous processing via the Standard method, offering structured organic details, advanced featured snippet data, or raw HTML.

### Important Parameters
*   **`keyword`**: The search query for which you want to retrieve SERP results; can include paid search operators (e.g., `site:`, `filetype:`) which increase task costs.
*   **`location` / `search_engine`**: Parameters defining the geographic location and specific search engine instance to emulate.
*   **Device / OS Types**: Specifies the emulation environment, supporting **Mobile** (iOS, Android) and **Desktop** (Windows, macOS).
*   **`depth`**: Sub-parameter defining the number of results to retrieve; setting this above the default value increases the task cost.
*   **`calculate_rectangles`**: A paid boolean parameter that, if set to `true`, doubles the base price of the task.
*   **`load_async_ai_overview`**: A paid boolean parameter that, if set to `true`, doubles the base price of the task.
*   **`pingback_url` / `postback_url`**: Optional callback URLs used in the Standard method to notify your system or deliver results automatically upon task completion.

### Constraints
*   **Rate Limits**: A maximum of 2,000 API calls per minute is allowed, with each POST request containing a limit of no more than 100 tasks.
*   **Cost Multipliers**: Task costs scale dynamically based on the formula: `cost = B * C * K * (D/default value)` where base price (`B`) is multiplied by factors for visual analysis (`C`), search operators (`K`), and depth (`D`).

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
