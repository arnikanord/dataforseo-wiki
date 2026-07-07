---
type: Concept
title: Merchant - Amazon - Products - Live - Html
description: Documentation for Merchant - Amazon - Products - Live - Html
resource: https://docs.dataforseo.com/v3/merchant/amazon/products/live/html
tags: [merchant, amazon, products, live, html]
timestamp: 2026-07-05T19:05:20.519Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves raw HTML results from Amazon product search pages in real-time based on a specified keyword and location. It allows you to target specific Amazon departments, apply filters like price ranges, and customize sorting options to collect page source data.

### Important Parameters

*   `keyword` (string, **Required**): The search query (up to 700 characters). 
*   `location_name` / `location_code` / `location_coordinate` (**Required** - *choose one*): Specifies the geographical location for the search engine results.
*   `language_name` / `language_code` (**Required** - *choose one*): Specifies the language of the search results.
*   `depth` (integer, Optional): Number of results to retrieve (default: `100`, max: `700`).
*   `max_crawl_pages` (integer, Optional): Maximum number of search result pages to crawl (max: `7`).
*   `department` (string, Optional): Filters results by standard Amazon departments (e.g., `"Electronics"`, `"Home & Kitchen"`).
*   `sort_by` (string, Optional): Rules to sort results, such as `relevance`, `price_low_to_high`, `price_high_to_low`, `featured`, `avg_customer_review`, or `newest_arrival`.
*   `price_min` / `price_max` (integer, Optional): Sets the minimum and maximum standard pricing filters.

### Constraints

*   Supports up to 2000 API calls per minute.
*   Each Live SERP API call can contain only one task in the POST array.
*   Setting the `price_min`, `price_max`, or `sort_by` parameters will automatically override and ignore any criteria set in the generic `search_param` field.
*   Accounts are billed per individual SERP containing up to 100 results; exceeding a depth of 100 may incur additional charges depending on the quantity of search engine results returned.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
