---
type: API Endpoint
title: Business data - Google - Hotel searches - Task post
description: Documentation for Business data - Google - Hotel searches - Task post
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_searches/task_post
tags: [business_data, google, hotel_searches, task_post]
timestamp: 2026-07-05T19:22:30.907Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

The Google Hotel Searches API allows users to programmatically submit search tasks to retrieve detailed hotel listing information from Google based on specific keyword, location, and language settings. Users can customize search parameters, filters such as ratings, amenities, and dates, and receive results asynchronously via task identifiers, pingbacks, or postbacks.

### **Important Parameters**

#### **Location & Language (At least one of each group is required)**
* **`location_name`** (string): Full name of the search location (e.g., `"New York,New York,United States"`). Autocomplete is applied to the search query.
* **`location_code`** (integer): Unique coordinate index representing the destination (e.g., `1023191`).
* **`location_coordinate`** (string): Coordinates in `"latitude,longitude"` format with up to 7 decimal digits.
* **`language_name`** (string) / **`language_code`** (string): Search engine interface language (e.g., `"English"` or `"en"`).

#### **Search Constraints & Filtering (Optional)**
* **`keyword`** (string): Optional search term up to 700 characters. If omitted, all hotels in the given location are matched.
* **`check_in`** / **`check_out`** (string): Dates in `"yyyy-mm-dd"` format. Defaults to tomorrow (check-in) and two days from today (check-out).
* **`adults`** (integer) / **`children`** (array): Guest split parameters. Up to 6 total guests are allowed. Children are represented by an array of their ages (0 to 17).
* **`stars`** (array): List of target hotel star ratings (e.g., `[3, 4, 5]`).
* **`amenities`** (array): Specific hotel filters (e.g., `["free_wifi", "pets_allowed"]`).
* **`depth`** (integer): Parsing depth limit of organic results (default `18`, maximum `140`).

---

### **Constraints**
* **Task Limit:** Up to 2,000 API calls per minute, with a strict maximum limit of **100 tasks per single POST request**. Over-limit submissions return a `40006` error.
* **Date Limits:** The `check_in` date cannot precede the current date. The `check_out` date cannot be less than or equal to `check_in`, and the total duration between check-in and check-out is capped at **30 days**.
* **Encoding Constraints:** Plus characters (`+`) inside the `keyword` field are decoded to spaces. For literal `%` character searches, URL-encode the value to `%25`.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
