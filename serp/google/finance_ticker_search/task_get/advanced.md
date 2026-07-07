---
type: Concept
title: Serp - Google - Finance ticker search - Task get - Advanced
description: Documentation for Serp - Google - Finance ticker search - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_ticker_search/task_get/advanced
tags: [serp, google, finance_ticker_search, task_get, advanced]
timestamp: 2026-07-05T17:39:45.620Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance ticker search overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Finance Ticker Search API

This API retrieves search results for financial instruments available on Google Finance based on a previously set task ID. It returns detailed real-time market data, including market indexes, asset pairs, and market instruments associated with your specified keyword, location, and language.

#### Endpoint
`GET https://api.dataforseo.com/v3/serp/google/finance_ticker_search/task_get/advanced/$id`

#### Important Parameters

* **`id`** *(path parameter, string, required)*: The unique task identifier in UUID format. Tasks must be requested within 30 days of creation.

#### Constraints
* **Authentication**: Requires Basic Authentication using your DataForSEO API credentials.
* **Format**: All responses are returned in JSON format (UTF-8 encoded).
* **Rate Limits**: Supports up to 2,000 API calls per minute.
* **Storage Limit**: Results are stored and available for free retrieval for 30 days after the task is posted.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
