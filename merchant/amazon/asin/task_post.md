---
type: API Endpoint
title: Merchant - Amazon - Asin - Task post
description: Documentation for Merchant - Amazon - Asin - Task post
resource: https://docs.dataforseo.com/v3/merchant/amazon/asin/task_post
tags: [merchant, amazon, asin, task_post]
timestamp: 2026-07-05T19:01:30.514Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Amazon ASIN Tasks API (`POST`)

This endpoint allows you to submit tasks to retrieve a full list of Amazon Standard Identification Numbers (ASINs) assigned to different variations or modifications of a product. Data is sent in JSON format to request structured product data by specifying the corresponding parent ASIN and targeting options.

## Important Parameters

### Required
- **`asin`** *(string)*: The unique Amazon product identifier (ASIN) to lookup.
- **`location_name`** OR **`location_code`** OR **`location_coordinate`**: 
  - `location_name` *(string)*: Full name of the search engine location (e.g., `United States`).
  - `location_code` *(integer)*: Location code (e.g., `2840`).
  - `location_coordinate` *(string)*: GPS coordinates formatted as `"latitude,longitude,radius"`.
- **`language_name`** OR **`language_code`**:
  - `language_name` *(string)*: Full language name (e.g., `English (United States)`).
  - `language_code` *(string)*: Language code (e.g., `en_US`).
- **`postback_data`** *(string)*: Required only if `postback_url` is specified. Defines the payload format; must be either `advanced` or `html`.

### Optional
- **`priority`** *(integer)*: Execution priority. `1` for normal (default) or `2` for high priority (additional charges apply).
- **`se_domain`** *(string)*: Custom Amazon country domain (e.g., `amazon.com`, `amazon.co.uk`).
- **`tag`** *(string)*: User-defined task identifier (up to 255 characters).
- **`postback_url`** *(string)*: Destination URL for receiving gzip-compressed results via POST upon task completion. 
- **`pingback_url`** *(string)*: Notification URL that receives a GET request once the task is completed.

## Constraints
- **Payload Limits**: A maximum of 100 tasks can be sent per single POST request.
- **Rate Limits**: Supports up to 2000 API calls per minute; tasks exceeding the 100-task limit in a single call will return error `40006`.
- **Server Timeout**: For callback delivery (`postback_url`/`pingback_url`), your receiving server must respond within 10 seconds or the connection will timeout and the results must be retrieved manually.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
