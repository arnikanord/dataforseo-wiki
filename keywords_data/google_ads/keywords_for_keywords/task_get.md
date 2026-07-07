---
type: Concept
title: Keywords data - Google ads - Keywords for keywords - Task get
description: Documentation for Keywords data - Google ads - Keywords for keywords - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_keywords/task_get
tags: [keywords_data, google_ads, keywords_for_keywords, task_get]
timestamp: 2026-07-05T18:13:06.313Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves Google Ads-suggested keyword ideas and corresponding search metrics for tasks previously submitted under the "Keywords for Keywords" service. Users can access these stored results free of charge within 30 days of posting the task.

### Endpoint
`GET https://api.dataforseo.com/v3/keywords_data/google_ads/keywords_for_keywords/task_get/$id`

### Key Parameters
* **`$id`** (Path Parameter, Required): A unique task identifier in UUID format returned when the task was initially created.

### Key Constraints
* **Availability Window**: Task results can only be retrieved for up to **30 days** after the task is posted.
* **Pricing**: Requesting task results is free; account charges are only applied when initially posting/creating the task.

### Important Response Fields
* **`search_volume`**: The average monthly search volume rate for the generated keyword ideas.
* **`competition`**: The competition level for paid search (returns `LOW`, `MEDIUM`, or `HIGH`).
* **`competition_index`**: A numeric competition metric ranging from `0` to `100`.
* **`low_top_of_page_bid` / `high_top_of_page_bid`**: The estimated minimum and maximum bid values (USD) required to display ads at the top of the first search results page.
* **`monthly_searches`**: An array containing historical search volume data broken down by year and month for the past 12 months.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
