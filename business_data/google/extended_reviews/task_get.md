---
type: Concept
title: Business data - Google - Extended reviews - Task get
description: Documentation for Business data - Google - Extended reviews - Task get
resource: https://docs.dataforseo.com/v3/business_data/google/extended_reviews/task_get
tags: [business_data, google, extended_reviews, task_get]
timestamp: 2026-07-05T19:26:55.711Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves detailed, location-specific Google Extended Reviews results for a local establishment using a previously generated unique task identifier. The returned data emulates the exact search engine results page (SERP) details at the time the task was set, disregarding personalized search history or user preferences.

### Key Parameters

*   **`id`** (Path Parameter / String): **Required**. The unique task identifier in UUID format returned when the task was initially set.
*   **`tasks_result`** (Response Array): Contains the review data, search parameters (`keyword`, `location_code`, `language_code`), and business metadata (`cid`, `place_id`, `rating`).
*   **`items`** (Response Array): Individual review elements including the `review_text`, `rating`, reviewer profile details, review timestamp, and owner responses.

### Constraints & Important Details

*   **Result Longevity:** Task results are stored and can be retrieved for free at any time within **30 days** of task creation.
*   **Pricing:** Your account is charged only during the POST request for setting the task; GET requests to retrieve the results are free.
*   **Testing:** Developer testing can be performed for free using the mock-data Sandbox URL with a dummy UUID (`00000000-0000-0000-0000-000000000000`).

<!-- AUTO:sibling-links -->
## Related methods

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
