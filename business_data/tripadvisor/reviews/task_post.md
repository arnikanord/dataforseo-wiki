---
type: API Endpoint
title: Business data - Tripadvisor - Reviews - Task post
description: Documentation for Business data - Tripadvisor - Reviews - Task post
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/reviews/task_post
tags: [business_data, tripadvisor, reviews, task_post]
timestamp: 2026-07-05T19:31:07.013Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to set up scraping tasks to collect user reviews from specific business entities or locations on Tripadvisor. Users can target reviews by submitting either a direct Tripadvisor page URL path or a specific keyword along with coordinate locations.

### Important Parameters

#### Required Parameters (Conditional)
* **`url_path` (string):** The unique path segment of the Tripadvisor business URL (e.g., `Hotel_Review-g60763-d23462501-Reviews-Margaritaville...html`). Required if `keyword` is not specified.
* **`keyword` (string):** The name of an existing business or place to search. Required if `url_path` is not specified; supports up to 700 characters.
* **`location_name` (string):** Full name of the target geographical location (e.g., `London,England,United Kingdom`). Required if `location_code` or `url_path` is not provided.
* **`location_code` (integer):** The specific search engine location code. Required if `location_name` or `url_path` is not provided.

#### Key Optional Parameters
* **`depth` (integer):** Number of reviews to parse. Defaults to `10` with a maximum limit of `4490` (billing occurs in increments of 10).
* **`ratings` (array):** Filters results by traveler ratings (possible values: `excellent`, `very_good`, `average`, `poor`, `terrible`).
* **`visit_type` (array):** Filter by type of traveler (e.g., `families`, `couples`, `solo`, `business`, `friends`).
* **`sort_by` (string):** Sort order for the returned reviews (`most_recent` or `detailed_reviews`).
* **`postback_url` / `pingback_url` (string):** Callback URLs used to deliver the scraping results automatically once the task is processed.

---

### Constraints

* **Rate Limits:** Maximum of 110 API calls per minute.
* **Batch Limits:** Each individual POST call can contain a maximum of 100 tasks; exceeding this limit yields error code `40006`.
* **Callback Timeout:** If using postback/pingback URLs, your destination server must respond within 10 seconds to prevent connection timeouts.
* **Billing Constraints:** Accounts are charged per 10 reviews returned, meaning depths are rounded up to the nearest multiple of ten (e.g., a depth of 11 is billed as 20 reviews).
* **Language Surcharge:** Specifying the optional `language_name` or `language_code` parameter incurs an extra request charge.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
