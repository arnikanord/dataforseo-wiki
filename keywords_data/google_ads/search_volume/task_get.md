---
type: Concept
title: Keywords data - Google ads - Search volume - Task get
description: Documentation for Keywords data - Google ads - Search volume - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/task_get
tags: [keywords_data, google_ads, search_volume, task_get]
timestamp: 2026-07-05T18:10:40.630Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Get Search Volume Results by ID

This API endpoint retrieves search volume, monthly trends, competition metrics, and cost-per-click (CPC) data for up to 1,000 keywords from a previously registered task. Results are stored and accessible free of charge for up to 30 days after the task is posted.

*   **HTTP Method:** `GET`
*   **Endpoint:** `https://api.dataforseo.com/v3/keywords_data/google_ads/search_volume/task_get/$id`

---

### Important Parameters & Constraints

*   **`id`** *(Path Parameter, String, Required)*: The unique task identifier in UUID format returned during the initial task registration.
*   **Authentication**: Requires Basic Authentication utilizing your DataForSEO API credentials ("login" and "password") encoded in Base64.
*   **Request Frequency**: Results must be retrieved within **30 days** of task registration.
*   **Response Handling**: The API returns results wrapped in a JSON-encoded `tasks` array. Key payload fields of note include:
    *   `keyword`: The decoded keyword value.
    *   `search_volume`: The monthly average search rate (returns `null` if no data exists).
    *   `monthly_searches`: An array providing granular, month-by-month search volumes for the past 12 months.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
