---
type: Concept
title: Business data - Google - Hotel searches - Live
description: Documentation for Business data - Google - Hotel searches - Live
resource: https://docs.dataforseo.com/v3/business_data/google/hotel_searches/live
tags: [business_data, google, hotel_searches, live]
timestamp: 2026-07-05T19:23:20.716Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Hotel Searches API

The Google Hotel Searches API provides real-time information about hotel listings on Google Hotels based on specific location and language settings. Users can retrieve details such as prices, ratings, and amenity indicators for both organic and paid hotel results.

#### Important Parameters

* **`location_name` / `location_code` / `location_coordinate`** (Required): You must specify exactly one of these parameters to identify the search engine target location.
* **`language_name` / `language_code`** (Required): You must specify exactly one of these parameters to determine the search language.
* **`keyword`** (Optional, String): A limit of up to 700 characters to filter hotel results; if omitted, the API returns general listings for the specified location.
* **`check_in` / `check_out`** (Optional, String): Reservation dates formatted as `"yyyy-mm-dd"`. 
* **`adults` / `children`** (Optional, Integer/Array): Booking occupants; supports up to 6 persons total (with children's ages specified dynamically in an array, e.g., `[13, 8]`).

#### Constraints

* **Rate Limits**: Up to 2,000 API calls per minute.
* **Date Range**: The `check_in` date cannot precede the current date, `check_out` must be greater than `check_in`, and the range between them cannot exceed 30 days.
* **Result Depth**: The `depth` parameter defaults to 18 and capped at a maximum of 140 results; charges are billed per unit of 18 organic results.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
