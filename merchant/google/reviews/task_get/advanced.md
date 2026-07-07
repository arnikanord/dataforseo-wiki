---
type: Concept
title: Merchant - Google - Reviews - Task get - Advanced
description: Documentation for Merchant - Google - Reviews - Task get - Advanced
resource: https://docs.dataforseo.com/v3/merchant/google/reviews/task_get/advanced
tags: [merchant, google, reviews, task_get, advanced]
timestamp: 2026-07-05T19:08:16.110Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Shopping Reviews API retrieves detailed product review data, including review text, titles, ratings, reviewer credentials, top keywords, and images, of items listed on the Google Shopping marketplace. Users query this endpoint with a previously set task ID to obtain highly accurate, localized, and personalized-ignored search engine results.

### Most Important Parameters & Constraints

- **`id`** *(string, Required)*: A unique task identifier in the [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format that was obtained during a POST task submission.
- **Data Retention**: Tasks and their results can be requested at any time within **30 days** of creation for free.
- **Sandbox Testing**: A free, non-chargeable sandbox endpoint is available using the task ID `00000000-0000-0000-0000-000000000000` to inspect dummy results.
- **Response Format**: Returned results contain a structured `tasks` array, containing a detailed `result` property where items are mapped as `google_shopping_review_item`.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
