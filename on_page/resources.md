---
type: Concept
title: On page - Resources
description: Documentation for On page - Resources
resource: https://docs.dataforseo.com/v3/on_page/resources
tags: [on_page, resources]
timestamp: 2026-07-05T18:47:15.522Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint returns a detailed overview of every resource found on crawled pages, including images, scripts, stylesheets, and broken elements. You can retrieve resource data for a specific page or the entire crawled site, with options to filter, sort, and paginate the results.

### Important Parameters

* **`id`** (string, **Required**): The unique identifier of the crawl task previously created using the Task POST endpoint.  
* **`url`** (string, Optional): Specifies a page URL to retrieve resources specifically for that page.
* **`limit`** (integer, Optional): The maximum number of resources to return. Default is `100`, maximum is `1000`.
* **`offset`** (integer, Optional): The offset in the results array to skip a specific number of resource elements. Default is `0`, maximum is `2000000`.
* **`filters`** (array, Optional): Set up to 8 logical filtering rules (e.g., matching size, type, or HTTPS status) using logical operators like `and`, `or`, and comparators.
* **`relevant_pages_filters`** (array, Optional): Filters resources based on the specific page conditions where they are located.
* **`order_by`** (array, Optional): Rules to sort results in ascending (`asc`) or descending (`desc`) order, supporting up to 3 sorting rules.
* **`search_after_token`** (string, Optional): A pagination token returned in responses to safely request sequentially large data pools (over 20,000 results) without timing out.

### Constraints

* All POST payload data must be formatted in valid UTF-8 JSON.
* A maximum of 8 rules is permitted inside the `filters` and `relevant_pages_filters` arrays.
* Sorting rules inside the `order_by` array are limited to a maximum of three.
* When using a `search_after_token` for pagination, all other payload parameters must remain identical to the original request.
