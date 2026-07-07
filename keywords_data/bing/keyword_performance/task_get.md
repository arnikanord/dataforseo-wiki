---
type: Concept
title: Keywords data - Bing - Keyword performance - Task get
description: Documentation for Keywords data - Bing - Keyword performance - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_performance/task_get
tags: [keywords_data, bing, keyword_performance, task_get]
timestamp: 2026-07-05T18:20:16.515Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bing Keyword Performance Results API

This endpoint retrieves aggregated keyword performance statistics, including ad position, clicks, impressions, and other metrics from Bing for a specific task. Results are segmented by device type (desktop, mobile, tablet) and are based on the parameters specified during task creation.

- **HTTP Method:** `GET`
- **Endpoint:** `https://api.dataforseo.com/v3/keywords_data/bing/keyword_performance/task_get/$id`

#### Important Parameters

| Parameter | Location | Type | Description |
| :--- | :--- | :--- | :--- |
| `id` | Path | string | **Required.** The unique task identifier in UUID format. |

#### Constraints & Rules

- **Data TTL:** Task results can be requested for free at any time within **30 days** of task creation.
- **Billing:** Charges are applied only for posting the task; retrieving the results using this endpoint is free.
- **Output Structure:** The endpoint outputs monthly performance metrics (`clicks`, `impressions`, `average_cpc`, `ctr`, `total_cost`, `average_bid`, and `ad_position`) grouped under nested `desktop`, `mobile`, and `tablet` device arrays.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
