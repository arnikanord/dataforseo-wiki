---
type: Concept
title: Serp - Youtube - Organic - Live - Advanced
description: Documentation for Serp - Youtube - Organic - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/youtube/organic/live/advanced
tags: [serp, youtube, organic, live, advanced]
timestamp: 2026-07-05T17:45:58.309Z
---
<!-- AUTO:breadcrumbs -->
Up: [organic overview](../overview.md) · [youtube overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Live YouTube Organic Advanced API

This API provides real-time search engine results page (SERP) data for the top 20 blocks on YouTube, targeted to specific location and language settings. It returns comprehensive details on organic search results, including channels, videos, playlists, and paid video configurations.

#### Important Parameters

*   **`keyword`** (string, *Required*): The search query, supporting up to 700 characters. Special characters like `+` and `%` must be URL-encoded (e.g., `%2B` and `%25`).
*   **`location_code`** (integer) or **`location_name`** (string) (*Required*): The identifier for the geographic target of the search (e.g., `2840` or `"United States"`). 
*   **`language_code`** (string) or **`language_name`** (string) (*Required*): The target search language (e.g., `"en"` or `"English"`).
*   **`device`** (string, *Optional*): The device type emulation to fetch results for. Supported values: `desktop`, `mobile`.
*   *`block_depth`* (integer, *Optional*): The parsing depth for the results. Defaults to `20`; cannot exceed `200` blocks.

#### Constraints

*   **Rate Limits:** Users can dispatch up to 2,000 API requests per minute.
*   **Payload Limit:** Each POST request is limited to exactly **one task** in the payload array for Live SERP calls. 
*   **Billing Structure:** Accounts are billed in increments of 20 results. Specifying a `block_depth` higher than 20 may incur additional charges if more results are returned.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
