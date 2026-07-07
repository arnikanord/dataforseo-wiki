---
type: Concept
title: Keywords data - Bing - Search volume history - Task get
description: Documentation for Keywords data - Bing - Search volume history - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume_history/task_get
tags: [keywords_data, bing, search_volume_history, task_get]
timestamp: 2026-07-05T18:17:35.927Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves historical search volume data for up to 1,000 specified Bing keywords using a previously generated unique task identifier. The response provides granular search volume metrics broken down by time periods (monthly, weekly, or daily) and segmentable by device types such as desktop, mobile, tablet, and non-smartphones.

---

### Key Parameters

* **`id`** (Path Parameter | String | Required): The unique task identifier in UUID format.
* **`id`** (Response Array | String): The task identifier returned within the tasks payload to correlate results.
* **`searches`** (Response Object): Contains historical search volume distributions categorized by device types (`desktop`, `non_smartphones`, `mobile`, `tablet`).
* **`period`** (Response String): The time interval aggregation of the returned historical data (defaults to `monthly`).

---

### Constraints & Rules

* **Method & Protocol:** Requests must use the `GET` method over HTTPS secure protocol.
* **Time Limit:** Task results are only stored and accessible for **30 days** after the task is posted to the system.
* **Pricing & Billing:** Your account is charged only during the POST request that creates the task; retrieving the results within the 30-day window via this GET endpoint is free.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
