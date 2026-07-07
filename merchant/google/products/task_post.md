---
type: API Endpoint
title: Merchant - Google - Products - Task post
description: Documentation for Merchant - Google - Products - Task post
resource: https://docs.dataforseo.com/v3/merchant/google/products/task_post
tags: [merchant, google, products, task_post]
timestamp: 2026-07-05T19:08:25.327Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Shopping Products API allows you to submit search queries to scrape product listings from Google Shopping, returning structured data such as product title, rank, price, and reviews. Results are tailored to specific geographical locations and languages, with the option to retrieve data asynchronously via postback or pingback notifications.

---

### Request Details
- **Endpoint:** `POST https://api.dataforseo.com/v3/merchant/google/products/task_post`
- **Content-Type:** `application/json` (UTF-8)

---

### Important Parameters

#### Required Parameters (Conditional)
*   **`keyword`** (string): The search query (maximum 700 characters). *Required unless a direct `url` is specified.*
*   **`location_name`** (string) OR **`location_code`** (integer) OR **`location_coordinate`** (string): The target location for the search. *One of these three fields must be provided.*
*   **`language_name`** (string) OR **`language_code`** (string): The target language of the search. *One of these two fields must be provided.*
*   **`postback_data`** (string): Specifies the datatype returned (`advanced` or `html`). *Required only if `postback_url` is defined.*

#### Optional Parameters
*   **`url`** (string): A direct search URL containing geolocation and language parameters.
*   **`priority`** (integer): Execution speed priority; `1` (normal, default) or `2` (high, incurs extra costs).
*   **`depth`** (integer): Number of results to retrieve (default: `40`, max: `120`).
*   **`price_min`** / **`price_max`** (integer): Filter products by a minimum or maximum price.
*   **`sort_by`** (string): Sorts results. Accepted values: `review_score`, `price_low_to_high`, `price_high_to_low`.

---

### Constraints
*   **Rate Limits:** A maximum of 2,000 API calls per minute is allowed.
*   **Batch Limits:** Each payload array can contain no more than 100 task objects. Exceeding this limit returns error `40006`.
*   **Exclusion Rules:** Using `price_min`, `price_max`, or `sort_by` will cause the generic `search_param` field to be ignored.
*   **Timeout:** External servers must respond to the API's postback callbacks within 10 seconds to prevent timeout disconnection.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
