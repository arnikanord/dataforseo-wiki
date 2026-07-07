---
type: Concept
title: Serp - Screenshot
description: Documentation for Serp - Screenshot
resource: https://docs.dataforseo.com/v3/serp/screenshot
tags: [serp, screenshot]
timestamp: 2026-07-05T17:10:40.620Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# Live Page Screenshot API

The Live Page Screenshot endpoint visualizes the HTML of a search engine results page (SERP) to capture and return an image of the page. Because generated image URLs hosted on DataForSEO storage expire after one day, it is highly recommended to download and save the screenshots to your own storage immediately.

---

### Important Constraints
- **Availability:** Requests can only be made within **7 days** of setting the initial search task.
- **Expiration:** Once the endpoint is called, the output image URL remains accessible for only **1 day**.
- **Billing:** Your account is charged **$0.004 per request** made to this endpoint.

---

### Key Parameters

| Field Name | Type | Key Constraints | Description |
| :--- | :--- | :--- | :--- |
| `task_id` | string | **Required** (UUID format) | The unique identifier of the associated SERP task. |
| `browser_preset` | string | Optional (`desktop`, `tablet`, `mobile`) | Resolves to preset resolutions matching your target device. |
| `browser_screen_width` | integer | Range: `240` - `9999` (Default: 1920/1024/390) | Custom width of the browser viewport in pixels. |
| `browser_screen_height` | integer | Range: `240` - `9999` (Default: 1080/1366/844) | Custom height of the browser viewport in pixels. |
| `browser_screen_scale_factor` | float | Range: `0.5` - `3.0` (Default: 1/2/3) | Custom zoom or browser scaling factor. |
| `page` | integer | Optional (Default: `1`) | The specific page number of the SERP results to screenshot. |
