---
type: Concept
title: On page - Page screenshot
description: Documentation for On page - Page screenshot
resource: https://docs.dataforseo.com/v3/on_page/page_screenshot
tags: [on_page, page_screenshot]
timestamp: 2026-07-05T18:49:55.515Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# OnPage API Page Screenshot

This endpoint captures full high-quality screenshots of targeted webpages to analyze layout and assets as seen by search engine crawlers. It is designed to render JavaScript and resources automatically while offering customization options for simulated devices.

---

### Important Parameters

#### Required
*   **`url`** (string): The absolute webpage URL to capture. Invalid links or domains returning `404` status codes will result in an `"error_message": "Screenshot is empty"` response.

#### Optional Configuration
*   **`browser_preset`** (string): Predefined screen configurations: `desktop` (1920x1080, scale 1), `mobile` (390x844, scale 3), or `tablet` (1024x1366, scale 2). Specifying this automatically overrides custom dimensions.
*   **`browser_screen_width`** (integer): Custom viewport width in pixels. (Min: `240` / Max: `9999`).
*   **`browser_screen_height`** (integer): Custom viewport height in pixels. (Min: `240` / Max: `9999`).
*   **`browser_screen_scale_factor`** (float): Custom device pixels ratio. (Min: `0.5` / Max: `3.0`).
*   **`full_page_screenshot`** (boolean): Set to `false` to capture only the area visible above the fold. Default is `true`.
*   **`disable_cookie_popup`** (boolean): Set to `true` to block cooke consent overlays from obscuring the screenshot. Default is `false`.

---

### Constraints & Rates

*   **Request Format:** All POST payloads must be submitted in JSON format with UTF-8 encoding.
*   **Batch Structure:** A maximum of **20 tasks** can be sent inside the array of a single POST request.  
*   **Rate Limits:** Users are limited to **2,000 API requests per minute**, with no more than **30 simultaneous requests** running in parallel.
