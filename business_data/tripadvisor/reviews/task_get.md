---
type: Concept
title: Business data - Tripadvisor - Reviews - Task get
description: Documentation for Business data - Tripadvisor - Reviews - Task get
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/reviews/task_get
tags: [business_data, tripadvisor, reviews, task_get]
timestamp: 2026-07-05T19:31:24.615Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Endpoint Description
This API endpoint retrieves comprehensive review and rating data for businesses listed on Tripadvisor based on a previously scheduled task ID. It returns detailed feedback metrics—including individual review text, ratings, visit dates, owner responses, and reviewer profiles—bypassing user personalization to match actual search results with high accuracy.

### Path Parameter
* **`id`** *(string, required)*: The unique task identifier in UUID format. Tasks remain available to fetch for up to 30 days.

### Key Response Fields
* **`tasks.result`** *(array)*: Contains the targeted Tripadvisor URL metadata, establishment details, and review metrics.
  * **`title`** *(string)*: The name of the local business establishment.
  * **`reviews_count`** *(integer)*: Total number of reviews on the listing.
  * **`rating_distribution`** *(object)*: Volumetric distribution of ratings across grades 1 through 5.
  * **`items`** *(array)*: Individual review documents, containing:
    * **`review_id`** *(string)*: Unique identifier of the review.
    * **`rating`** *(object)*: Ratings breakdown (typically mapped on a `Max5` rating system).
    * **`review_text`** *(string)*: Written feedback provided by the customer.
    * **`user_profile`** *(object)*: Details on the reviewer including name, location, and global reviews count.
    * **`responses`** *(array)*: Official owner replies containing response text, IDs, and timestamps.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
