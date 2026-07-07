---
type: Concept
title: Keywords data - Bing - Audience estimation - Task get
description: Documentation for Keywords data - Bing - Audience estimation - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/bing/audience_estimation/task_get
tags: [keywords_data, bing, audience_estimation, task_get]
timestamp: 2026-07-05T18:22:55.718Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves the monthly estimated audience size, budget and bid suggestions, and engagement metrics for a Bing ad campaign based on previously submitted targeting criteria. Users can request results for free using a unique task identifier within 30 days of posting the task.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/bing/audience_estimation/task_get/$id`

### Key Parameters & Constraints

*   **`id`** (Path Parameter, string, Required): 
    *   Must be a unique task identifier formatted as a **UUID** (e.g., `10081455-0001-0110-0000-c75b21dcca1c`).
    *   Valid for **30 days** after creating the task.
*   **Authentication**: Required via Basic Auth using your DataForSEO credentials.
*   **Response Format**: Returns a JSON object containing a `tasks` array, which includes audience ranges (`est_audience_size`), performance metrics (`est_impressions`, `est_clicks`, `est_ctr`, `est_spend`), and optimization recommendations (`suggested_bid`, `suggested_budget`).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
