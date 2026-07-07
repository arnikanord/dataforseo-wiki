---
type: Concept
title: App data - Google - App reviews - Task get - Advanced
description: Documentation for App data - Google - App reviews - Task get - Advanced
resource: https://docs.dataforseo.com/v3/app_data/google/app_reviews/task_get/advanced
tags: [app_data, google, app_reviews, task_get, advanced]
timestamp: 2026-07-05T19:14:09.613Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [app data overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves detailed feedback and review data for specific applications listed on Google Play using a unique task identifier. It returns ratings, review content, user profile information, review submission dates, and developer responses modeled accurately around your target location and language settings.

---

### Key Parameters & Constraints

#### Request Parameters
*   **`id`** *(string, Required)*: A unique task identifier in the [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format generated when the task was initially set. This identifier is valid to request results for up to **30 days**.

#### Key Response Parameters
*   **`rating`** *(object)*: Details the app's overall rating, containing the rating type (e.g., `Max5`), weight, and average value.
*   **`reviews_count`** *(integer)*: The total number of reviews available on Google Play for the specified app.
*   **`items`** *(array)*: Array containing individual reviews, including specific metrics:
    *   **`review_text`** *(string)*: Actual content of the user review.
    *   **`helpful_count`** *(integer)*: The number of users who voted the review as helpful.
    *   **`user_profile`** *(object)*: The reviewer's profile metadata (`profile_name` and `profile_image_url`).
    *   **`responses`** *(array)*: Contains any reply text, author, and timestamp submitted by the app developer.

---

### Endpoint URL
```http
GET https://api.dataforseo.com/v3/app_data/google/app_reviews/task_get/advanced/$id
```

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
