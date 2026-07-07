---
type: Concept
title: Business data - Google - Hotel info - Live - Html
description: Documentation for Business data - Google - Hotel info - Live - Html
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_info/live/html
tags: [business_data, google, hotel_info, live, html]
timestamp: 2026-07-05T19:25:20.613Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [business data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

The Google Hotel Info HTML API retrieves unstructured raw HTML data for a specific hotel entity from the Google Hotels platform. It allows users to obtain comprehensive hotel details, including service descriptions, ratings, amenities, and pricing, formatted for specific locations and languages.

### Endpoint
`POST https://api.dataforseo.com/v3/business_data/google/hotel_info/live/html`

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `hotel_identifier` | string | **Yes** | Unique identifier of the hotel entity on Google (e.g., `ChYIq6SB--i6p6cpGgovbS8wN2s5ODZfEAE`). |
| `location_name` | string | **Yes\*** | Full name of search location (e.g., `London,England,United Kingdom`). |
| `location_code` | integer | **Yes\*** | Search engine location code (e.g., `2840`). |
| `location_coordinate` | string | **Yes\*** | GPS coordinates in `"latitude,longitude"` format. |
| `language_name` | string | **Yes\*\*** | Full name of search language (e.g., `English`). |
| `language_code` | string | **Yes\*\*** | Search engine language code (e.g., `en`). |
| `check_in` | string | No | Check-in date in `"yyyy-mm-dd"` format (Defaults to tomorrow's date). |
| `check_out` | string | No | Check-out date in `"yyyy-mm-dd"` format (Defaults to 2 days from now). |
| `adults` | integer | No | Number of adult guests (Defaults to `2`). |
| `children` | array | No | Ages of accompanying children (e.g., `[13, 8]`). |

*\*One of `location_name`, `location_code`, or `location_coordinate` must be specified.*  
*\*\*One of `language_name` or `language_code` must be specified.*

### Constraints
* **Format:** All payload data must be sent as JSON in UTF-8 encoding.
* **Rate Limit:** Up to 2000 API calls per minute.
* **Payload Limit:** A maximum of 100 task elements per POST request is recommended for large batches.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
