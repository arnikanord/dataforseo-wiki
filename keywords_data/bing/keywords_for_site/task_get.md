---
type: Concept
title: Keywords data - Bing - Keywords for site - Task get
description: Documentation for Keywords data - Bing - Keywords for site - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keywords_for_site/task_get
tags: [keywords_data, bing, keywords_for_site, task_get]
timestamp: 2026-07-05T18:18:36.117Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves up to 3,000 keyword suggestions derived from a specified website using Bing Ads data. The returned payload includes search volumes, 12-month search trends, cost-per-click (CPC) values, and paid search competition metrics.

---

### Key Request Parameter
* **`id`** *(string, Required)*: A unique task identifier in UUID format. Tasks must be fetched within 30 days of posting.

---

### Key Response Parameters & Constraints
* **`result`** *(array)*: Contains the targeted keyword data.
  * **`keyword`** *(string)*: The generated keyword idea.
  * **`competition`** *(float)*: Paid SEO competition levels on Bing (Possible values: `0.1` for low, `0.5` for medium, and `0.9` for high).
  * **`cpc`** *(float)*: The average historical cost-per-click in USD.
  * **`search_volume`** *(integer)*: The approximate monthly average search volume on the Bing search engine.
  * **`monthly_searches`** *(array)*: Contains individual `year`, `month`, and `search_volume` integers tracking search volume dynamics over the past 12 months.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
