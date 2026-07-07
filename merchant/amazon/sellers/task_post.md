---
type: API Endpoint
title: Merchant - Amazon - Sellers - Task post
description: Documentation for Merchant - Amazon - Sellers - Task post
resource: https://docs.dataforseo.com/v3/merchant/amazon/sellers/task_post
tags: [merchant, amazon, sellers, task_post]
timestamp: 2026-07-05T19:03:00.619Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint allows you to set tracking tasks to retrieve a list of sellers for a specified Amazon product based on its unique ASIN. The returned seller details include product condition, pricing, shipment information, and ratings relative to your selected location and language.

### Most Important Parameters

*   `asin` (string, **Required**): The unique Amazon Standard Identification Number of the target product (e.g., `B085RFFC9Q`).
*   `location_name` or `location_code` or `location_coordinate` (string/integer, **Required**): The location settings for the query; you must provide exactly one of these identifiers.
*   `language_name` or `language_code` (string, **Required**): The language settings for the query; you must provide exactly one of these identifiers.
*   `priority` (integer, Optional): Task execution priority where `1` represents normal speed (default) and `2` represents high execution speed (surcharges apply).
*   `postback_url` (string, Optional): The server endpoint where DataForSEO will push tasks results in `gzip` format once ready.
*   `postback_data` (string, **Required** if `postback_url` is used): Specifies the returned data type format, supporting `advanced` or `html`.

### Constraints

*   **Rate Limits**: A maximum of 2,000 API calls per minute is allowed, with each POST request carrying no more than 100 tasks.
*   **Response Timeout**: Your postback/pingback server must respond within 10 seconds, otherwise the connection will abort and the task results will be moved to the 'Tasks Ready' queue.
*   **Payload Format**: All request payloads must be encoded in JSON format (UTF-8).

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
