---
type: Concept
title: Serp - Google - Search by image - Overview
description: Documentation for Serp - Google - Search by image - Overview
resource: https://docs.dataforseo.com/v3/serp/google/search_by_image/overview
tags: [serp, google, search_by_image, overview]
timestamp: 2026-07-05T17:24:31.123Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Search By Image SERP API retrieves search results from Google Lens for a specific image based on designated locations and search engine parameters. Emulating desktop-only searches, it delivers structured data (such as image positions, URLs, and titles) or raw HTML from the top 100 visual search results.

### Important Parameters
* **`image_url` / Image Input (Implicit):** The source image to be analyzed by Google Lens.
* **`location` / `language` / `device`:** Parameters to define the search origin and locale (strictly limited to `desktop` device type).
* **`postback_url` / `pingback_url`:** Optional callback URLs used to receive notifications or payload results automatically once the task is processed.
* **`priority`:** Task execution speed setting, supporting either `Normal` or `High` priority.

### Constraints
* **Device Limit:** Results are strictly limited to `desktop` search emulation only.
* **API Limits:** A maximum of 2,000 combined POST and GET API calls are allowed per minute.
* **Batch Size:** Each POST request can contain a maximum of 100 individual tasks.
* **Workflow:** Requires a two-step Standard method (separate POST and GET requests) unless a callback URL is configured.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
