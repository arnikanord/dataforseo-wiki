---
type: Concept
title: Keywords data - Bing - Search volume - Task get
description: Documentation for Keywords data - Bing - Search volume - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume/task_get
tags: [keywords_data, bing, search_volume, task_get]
timestamp: 2026-07-05T18:16:10.614Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves completed Bing keyword search volume data, historical monthly trends, cost-per-click (CPC), and paid search competition levels for a previously submitted task. Users are charged only for the creation of the task, and the results can be retrieved for free within 30 days of posting.

### Endpoint
`GET  https://api.dataforseo.com/v3/keywords_data/bing/search_volume/task_get/$id`

---

### Key Parameters

#### Path Parameter
* **`id`** *(string, Required)*: The unique task identifier in UUID format generated upon task creation. 

#### Key Response Fields
* **`tasks.[].result.[].search_volume`** *(integer)*: Average monthly keyword searches rounded to the nearest ten.
* **`tasks.[].result.[].cpc`** *(float)*: Historical average cost-per-click in USD associated with the keyword.
* **`tasks.[].result.[].competition`** *(float)*: Relative paid search competition level on Bing Ads (typically represented by values: `0.1` for low, `0.5` for medium, and `0.9` for high).
* **`tasks.[].result.[].monthly_searches`** *(array)*: Twelve-month historical search volume array containing fields for `year`, `month`, and rounded `search_volume` for trend analysis.

---

### Constraints & Requirements
* **Lifecycle Constraint**: Task results are only available for extraction within **30 days** of task creation.
* **Authentication**: Requires HTTP Basic Authentication using credentials retrieved from the user's DataForSEO account.
* **Nullability**: Critical metrics like `cpc`, `device`, `competition`, and `monthly_searches` will return `null` if no historical data is available.
* **Category Exclusion**: The `categories` array in this specific endpoint will always return `null`.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
