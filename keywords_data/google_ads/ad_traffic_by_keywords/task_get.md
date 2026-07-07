---
type: Concept
title: Keywords data - Google ads - Ad traffic by keywords - Task get
description: Documentation for Keywords data - Google ads - Ad traffic by keywords - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/ad_traffic_by_keywords/task_get
tags: [keywords_data, google_ads, ad_traffic_by_keywords, task_get]
timestamp: 2026-07-05T18:14:15.714Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves forecasting traffic metrics (such as clicks, CPC, and total cost) for keywords specified in a previously created Google Ads task. It returns bulk data for the entire campaign, allowing users block-level estimations that are more granular than legacy search volume queries.

### API Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/google_ads/ad_traffic_by_keywords/task_get/$id`

### Key Parameters & Constraints

#### Path Parameter
* **`id`** *(string, Required)*: The unique task identifier in UUID format returned during task creation. It must be queried within **30 days** of task creation.

#### Notable Response Parameters (Result Array)
* **`average_cpc`** *(float)*: The estimated average cost-per-click (USD) based on your bid and specified time period.
* **`clicks`** *(float)*: The projected number of clicks the advertisement is expected to receive.
* **`cost`** *(float)*: The estimated absolute cost (USD) for running the ad within the designated period.
* **`match`** *(string)*: The requested keyword match level (`exact`, `broad`, or `phrase`).
* **`impressions`** *(float, Deprecated)*: This parameter is deprecated and will always return `null`.
* **`ctr`** *(float, Deprecated)*: This parameter is deprecated and will always return `null`.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
