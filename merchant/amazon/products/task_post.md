---
type: API Endpoint
title: Merchant - Amazon - Products - Task post
description: Documentation for Merchant - Amazon - Products - Task post
resource: https://docs.dataforseo.com/v3/merchant/amazon/products/task_post
tags: [merchant, amazon, products, task_post]
timestamp: 2026-07-05T19:04:10.601Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Amazon Products Tasks API

This endpoint allows you to set scraping tasks to retrieve Amazon product listings based on specific search keywords, locations, and languages. You can submit queries to monitor e-commerce results and receive structured product data asynchronously via pingbacks or postbacks.

## Important Parameters

### Required Parameters
*   `keyword` (string): The search query to look up on Amazon. Maximum length is 700 characters.
*   **Location Identifier** (Specify exactly one of the following):
    *   `location_name` (string): Full name of the location (e.g., `"United States"`).
    *   `location_code` (integer): Unique geographic location code.
    *   `location_coordinate` (string): Latitude, longitude, and radius formatted as `"latitude,longitude,radius"`.
*   **Language Identifier** (Specify exactly one of the following):
    *   `language_name` (string): Full name of the target language (e.g., `"English (United States)"`).
    *   `language_code` (string): Code for the target language (e.g., `"en_US"`).
*   `postback_data` (string): Required **only if** `postback_url` is specified. Must be either `advanced` or `html`.

### Optional & Filtering Parameters
*   `depth` (integer): Parsing depth of results to retrieve (default: `100`, max: `700`).
*   `department` (string): Filter by a specific Amazon department (e.g., `"Electronics"`, `"Home & Kitchen"`).
*   `price_min` / `price_max` (integer): Constraints to set the price range filter.
*   `sort_by` (string): Selection for sorting behavior (e.g., `relevance`, `price_low_to_high`, `price_high_to_low`).
*   `postback_url` / `pingback_url` (string): System endpoints to receive the scraped data or job completion notifications.

---

## Constraints

*   **Format**: All payload data must be wrapped within a JSON array (UTF-8 encoded) containing a maximum of 100 task objects per POST request. 
*   **Rate Limits**: A maximum rate limit of 2,000 API calls per minute is permitted. Exceeding 100 tasks per single POST request will trigger a `40006` error for the overflowing tasks.
*   **Parameter Exclusions**: If `price_min`, `price_max`, or `sort_by` are set, any values configured within the `search_param` parameter are automatically ignored.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
