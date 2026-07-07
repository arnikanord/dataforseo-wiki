---
type: Concept
title: Serp - Google - Ai mode - Live - Html
description: Documentation for Serp - Google - Ai mode - Live - Html
resource: https://docs.dataforseo.com/v3/serp/google/ai_mode/live/html
tags: [serp, google, ai_mode, live, html]
timestamp: 2026-07-05T17:16:26.843Z
---
<!-- AUTO:breadcrumbs -->
Up: [ai mode overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google AI Mode Live SERP HTML API retrieves the raw HTML of search engine results based on a specified keyword, location, and language. It is a synchronous (Live) service designed to capture up to 100 search engine results in real-time.

### Endpoint
*   **Method:** `POST`
*   **URL:** `https://api.dataforseo.com/v3/serp/google/ai_mode/live/html`

### Important Parameters & Constraints

#### Required Request Parameters
*   **`keyword`** (string)  
    *The search query (maximum of 700 characters). Special characters must be URL-encoded (e.g., encode `%` as `%25`, and `+` as `%2B`).*
*   **Location** *(Exactly one of the following must be provided)*:
    *   **`location_name`** (string): The full name of the target search location (e.g., `"London,England,United Kingdom"`).
    *   **`location_code`** (integer): The unique geographic identifier code (e.g., `2840`).
    *   **`location_coordinate`** (string): GPS coordinates formatted as `"latitude,longitude,radius"` (e.g., `"53.476225,-2.243572,200"`).
*   **Language** *(Exactly one of the following must be provided)*:
    *   **`language_name`** (string): The full name of the target search language (e.g., `"English"`).
    *   **`language_code`** (string): The search engine language code (e.g., `"en"`).

#### Optional Request Parameters
*   **`device`** (string)  
    *The device emulator type: `"desktop"` (default) or `"mobile"`.*
*   **`os`** (string)  
    *The operating system to emulate. If `device` is `"desktop"`, choose `"windows"` (default) or `"macos"`. If `device` is `"mobile"`, choose `"android"` (default) or `"ios"`.*
*   **`tag`** (string)  
    *An optional custom task identifier (maximum 255 characters).*

#### Key Output Parameters
*   **`html`** (string)  
    *The raw HTML content of the target Google Search results page.*

#### API Limits & Constraints
*   **Rate Limit:** Up to 2,000 API calls per minute.
*   **Task Limit:** Each Live API call can contain only 1 task inside the post payload array.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
