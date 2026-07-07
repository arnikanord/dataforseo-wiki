---
type: Concept
title: Keywords data - Google ads - Keywords for site - Task get
description: Documentation for Keywords data - Google ads - Keywords for site - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_site/task_get
tags: [keywords_data, google_ads, keywords_for_site, task_get]
timestamp: 2026-07-05T18:11:40.610Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves up to 2,000 domain-relevant keywords along with their search volumes, trends, bids, and competition details using a POST-created task's unique identifier. The service is based on the Google Ads API, allowing you to access cached results for free within 30 days of posting the task.

### Key Parameter
* **`id`** (Path, string, **Required**): The unique task identifier in UUID format used to retrieve the stored keyword data results.

### Constraints
* **Availability Window**: Task result data is only available for retrieval within **30 days** after creating the task.
* **Volume Limit**: Returns a maximum of **2,000** keyword suggestions per request.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
