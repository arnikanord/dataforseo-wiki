---
type: API Endpoint
title: Business data - Google - Reviews - Task post
description: Documentation for Business data - Google - Reviews - Task post
resource: https://docs.dataforseo.com/v3/business_data/google/reviews/task_post
tags: [business_data, google, reviews, task_post]
timestamp: 2026-07-05T19:25:40.622Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to programmatically set tasks to retrieve user reviews for specific local business establishments from Google SERPs. You can target specific searches using either business identifiers or location-based keywords and receive the aggregated results once processing is complete.

---

### Important Parameters

#### Identification Parameters (At least one is **Required**)
*   `keyword` (string): The name of the local establishment (maximum 700 characters). 
*   `cid` (string): Unique, Google-defined ID of the business entity (e.g., `194604053573767737`).
*   `place_id` (string): Identifier of the business entity in Google Maps (e.g., `GhIJQWDl0CIeQUARxks3icF8U8A`).

#### Location Parameters (At least one is **Required**)
*   `location_name` (string): Full name of the search location (e.g., `"London,England,United Kingdom"`).
*   `location_code` (integer): Search engine location code (e.g., `2840`).
*   `location_coordinate` (string): GPS coordinates specified in `"latitude,longitude,radius"` format.

#### Language Parameters (At least one is **Required**)
*   `language_name` (string): Full name of the search language (e.g., `"English"`).
*   `language_code` (string): Search engine language code (e.g., `"en"`).

#### Optional Parameters
*   `depth` (integer): The number of reviews to parse. Defaults to `10` with a maximum value of `4490`. 
*   `sort_by` (string): Sorting criterion for reviews. Accepted values: `newest`, `highest_rating`, `lowest_rating`, or `relevant` (default).
*   `priority` (integer): Task execution priority. `1` is normal (default), and `2` is high priority (incurs extra charges).
*   `postback_url` / `pingback_url` (string): Callback URLs for receiving results or completion notifications automatically.

---

### Constraints
*   **Request Limit**: Up to 2,000 API calls per minute, with a maximum of 100 tasks allowed per individual POST call. Tasks exceeding this limit will return error code `40006`.
*   **Billing Metric**: Accounts are charged on a tiered system for every 10 reviews returned (e.g., requesting a `depth` of 11 will cost the equivalent of 20 reviews).
*   **Search Limitations**: Queries containing specialized operators (like `site:`, `link:`, `info:`) multiply the base task cost by 5, while queries utilizing the `cache:` parameter are entirely unsupported and trigger validation errors.
*   **Callback Timeout**: Server endpoints specified in `postback_url` or `pingback_url` must respond within 10 seconds, or the connection will abort and the task will be moved to the 'Tasks Ready' queue.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
