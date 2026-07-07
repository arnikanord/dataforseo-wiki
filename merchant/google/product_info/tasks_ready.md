---
type: API Endpoint
title: Merchant - Google - Product info - Tasks ready
description: Documentation for Merchant - Google - Product info - Tasks ready
resource: https://docs.dataforseo.com/v3/merchant/google/product_info/tasks_ready
tags: [merchant, google, product_info, tasks_ready]
timestamp: 2026-07-05T19:07:20.635Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google Shopping Product Info Completed Tasks API

The **Tasks Ready** endpoint retrieves a list of completed, uncollected Google Shopping Product Info tasks. It is designed for standard method integration when a `postback_url` is not specified, allowing you to fetch task IDs and then retrieve the results via the Task GET endpoint.

## Important Constraints

*   **Rate Limits:** Up to 20 API calls per minute.
*   **Result Limits:** Each call returns up to 1,000 tasks completed within the last three days.
*   **Data Retention:** Tasks are automatically removed from the list once collected or after three days have passed since completion.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear on this list unless the postback request to your server fails (returning an HTTP status code outside of the `200-300` range).

## Key Parameters

### Request Headers
*   **`Authorization`** `(string, Required)`: Basic authorization credentials (using your DataForSEO login and password).
*   **`Content-Type`** `(string, Required)`: Must be set to `application/json`.

### Available Endpoints (GET)
*   `https://api.dataforseo.com/v3/merchant/google/product_info/tasks_ready` (Specific to Google)
*   `https://api.dataforseo.com/v3/merchant/$se/tasks_ready` (Dynamic search engine placeholder)
*   `https://api.dataforseo.com/v3/merchant/tasks_ready` (Global Merchant API endpoint)

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
