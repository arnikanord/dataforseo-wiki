---
type: Concept
title: Business data - Google - My business info - Task get
description: Documentation for Business data - Google - My business info - Task get
resource: https://docs.dataforseo.com/v3/business_data/google/my_business_info/task_get
tags: [business_data, google, my_business_info, task_get]
timestamp: 2026-07-05T19:21:06.315Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation defines the schema for retrieving Google Business Profile data returned from search engine results pages (SERPs). It provides detailed business insights including contact details, ratings, operating timetables, popular busy times, directory hierarchies, and offered services.

### Key Parameters and Constraints

#### Core Search metadata
* `se_domain` (String): Search engine domain used to query the business information.
* `location_code` (Integer): Location criteria code used in the POST request.
* `language_code` (String): Language setting for the search request.

#### Business Identification & Location
* `cid` (String): Google-defined Client ID, a unique identifier for local establishments used to query the Google Reviews API.
* `place_id` (String): Unique place identifier used for Google Map integrations.
* `latitude` / `longitude` (Float): Maps coordinates coordinates (e.g., `51.584091`).

#### Key Objects & Performance Data
* `rating` (Object): Contains the aggregate score (`value`), amount of feedback (`votes_count`), and a breakdown of star levels (`rating_distribution`).
* `popular_times` (Object): Time-bound relative popularity metrics (`popular_index` scaled `0` to `100`) mapped by hour and day of the week.
* `local_business_links` (Array): Interactive interaction URLs segmented by link types like `reservation`, `order` (delivery), or `menu`.
* `directory` (Array): Co-located businesses at the same address (e.g., nested inside a mall), matching Google's "At this place" feature.
* `services` (Array): Structural list of local services, containing categorization, description, and pricing models (`current`, `regular`, and `currency` in ISO format).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
