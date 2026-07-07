---
type: Concept
title: Business data - Tripadvisor - Overview
description: Documentation for Business data - Tripadvisor - Overview
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/overview
tags: [business_data, tripadvisor, overview]
timestamp: 2026-07-05T19:29:31.314Z
---
<!-- AUTO:breadcrumbs -->
Up: [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

## Tripadvisor Overview API

This API retrieves public details and user reviews for business entities listed on Tripadvisor based on targeted search queries or specific page paths. It operates via a standard asynchronous workflow (POST/GET) with support for postback/pingback webhooks to deliver structured business data, ratings, and reviewer profiles.

### Important Parameters

* **`keyword`** *(string)*: The business name or category (e.g., `"pizza restaurant"`) used to search Tripadvisor. Required for Tripadvisor Search.
* **`url_path`** *(string)*: The unique relative path of a business's Tripadvisor URL (e.g., `Hotel_Review-g60763-d23462501-...html`). Required for Tripadvisor Reviews.
* **`location`** *(string)*: The target geographical location, specified using the supported List of Locations.
* **`postback_url` / `pingback_url`** *(string)*: Optional webhook endpoints to receive notification or data delivery automatically upon task completion.

### Constraints

* **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute.
* **Batch Limits**: Each POST request can contain a maximum of 100 individual tasks.
* **Input Accuracy**: The `url_path` parameter must precisely match an existing, active Tripadvisor URL identifier to successfully return review data.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [reviews](reviews/index.md)
- [search](search/index.md)
<!-- /AUTO:child-links -->
