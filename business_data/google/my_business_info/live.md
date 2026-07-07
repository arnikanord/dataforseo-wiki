---
type: Concept
title: Business data - Google - My business info - Live
description: Documentation for Business data - Google - My business info - Live
resource: https://docs.dataforseo.com/v3/business_data/google/my_business_info/live
tags: [business_data, google, my_business_info, live]
timestamp: 2026-07-05T19:21:25.508Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This API payload returns detailed Google My Business profile information harvested from search engine results pages (SERPs). It delivers local business attributes, operating timetables, customer ratings, popular times, and related directory sub-entities to aid local SEO tracking.

---

### Important Parameters & Constraints

#### Key Identifiers
* **`cid`** *(string)*: Unique Google-defined client ID for the local establishment; can be used directly with the Google Reviews API.
* **`place_id`** *(string)*: Google-defined unique place identifier.
* **`feature_id`** *(string)*: Unique identifier of the element in the SERP.

#### Business Details
* **`title`** *(string)*: The name of the business entity.
* **`address_info`** *(object)*: Contains location details including `city`, `zip`, `region`, and `country_code` *(ISO format)*.
* **`latitude` / `longitude`** *(float)*: Coordinates of the establishment on Google Maps.
* **`current_status`** *(string)*: Restricted to the following operating statuses: `opened`, `closed`, `temporarily_closed`, `closed_forever`.

#### Price & Ratings
* **`price_level`** *(string)*: Property price category; accepts values: `inexpensive`, `moderate`, `expensive`, `very_expensive` (or `null`).
* **`hotel_rating`** *(integer)*: Class rating for hotels, ranging between `1` and `5` stars (or `null`).
* **`rating`** *(object)*: Contains overall score attributes (`value`, `votes_count`) alongside a `rating_distribution` breakdown mapping 1-star to 5-star counts.

#### Nested Structures
* **`popular_times`** *(object)*: Captures hourly busyness tracking mapped from `0` to `100` (`popular_index`) for each day of the week.
* **`services`** *(array)*: Lists offered services, including structured `price` information and corresponding `currency` in three-letter ISO 4217 format.
* **`directory`** *(array)*: Contains nested business profiles sharing the same physical address (e.g., shops located inside a shopping mall).

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
