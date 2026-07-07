---
type: Concept
title: Dataforseo labs - Apple - App competitors - Live
description: Documentation for Dataforseo labs - Apple - App competitors - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/apple/app_competitors/live
tags: [dataforseo_labs, apple, app_competitors, live]
timestamp: 2026-07-05T18:43:05.645Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a list of App Store mobile applications that compete with a specified target app based on shared ranking keywords. It returns competitor app IDs along with metrics such as search volume, ranking positions, and keyword intersection counts.

### Endpoint
`POST https://api.dataforseo.com/v3/dataforseo_labs/apple/app_competitors/live`

### Key Request Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `app_id` | string | **Yes** | The numeric ID located in the target app's App Store URL (e.g., `"835599320"`). |
| `location_name` | string | **Yes**\* | Full name of the location. Currently supports `"United States"` only. |
| `location_code` | integer | **Yes**\* | Location code identifier (e.g., `2840`). |
| `language_name` | string | **Yes**\* | Full name of the language. Currently supports `"English"` only. |
| `language_code` | string | **Yes**\* | Language code identifier (e.g., `"en"`). |
| `filters` | array | No | Conditions to filter results (max 8 filters), e.g., `["intersections", ">=", 500]`. |
| `order_by` | array | No | Rules to sort results (max 3 rules), e.g., `["intersections,desc"]`. |
| `limit` | integer | No | Maximum number of records to return. Default: `100`; Maximum: `1000`. |
| `offset` | integer | No | Offset value for paginating through the result list. Default: `0`. |

*\*Note: You must specify either `location_name` OR `location_code`, and either `language_name` OR `language_code`.*

### Constraints & Rate Limits
*   **Payload Format:** Must be sent as a UTF-8 encoded JSON array.
*   **Rate Limits:** Up to 2,000 API calls per minute.
*   **Geographic Restrictions:** Currently limited to **US** location and **English** language only.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
