---
type: Concept
title: Backlinks - Bulk new lost referring domains - Live
description: Documentation for Backlinks - Bulk new lost referring domains - Live
resource: https://docs.dataforseo.com/v3/backlinks/bulk_new_lost_referring_domains/live
tags: [backlinks, bulk_new_lost_referring_domains, live]
timestamp: 2026-07-05T18:57:56.813Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves the count of new and lost referring domains pointing to specified targets (domains, subdomains, or webpages) within a defined time frame. It supports historical data lookups going back up to 365 days.

### Endpoint
*   **Method:** `POST`
*   **URL:** `https://api.dataforseo.com/v3/backlinks/bulk_new_lost_referring_domains/live`

### Key Request Parameters

| Field Name | Type | Required / Optional | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `targets` | Array of strings | **Required** | Max 1000 targets | Domains/subdomains (without `https://` / `www.`) or webpages (absolute URL with scheme). |
| `date_from` | String | Optional | Format: `"yyyy-mm-dd"`. Min value: 1 year ago. | Starting date for the comparison threshold. Default is today minus 1 month. |
| `tag` | String | Optional | Max 255 characters | User-defined identifier returned in the response. |

### API Limitations & Rate Limits
*   **Maximum concurrent requests:** 30
*   **Rate Limit:** 2,000 API calls per minute
*   **Data Format:** JSON (UTF-8 encoding)

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
