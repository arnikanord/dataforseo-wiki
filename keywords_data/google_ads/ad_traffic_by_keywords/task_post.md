---
type: API Endpoint
title: Keywords data - Google ads - Ad traffic by keywords - Task post
description: Documentation for Keywords data - Google ads - Ad traffic by keywords - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/ad_traffic_by_keywords/task_post
tags: [keywords_data, google_ads, ad_traffic_by_keywords, task_post]
timestamp: 2026-07-05T18:13:40.617Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Ad Traffic By Keywords API allows you to set tasks for retrieving statistical estimates of CPC, cost, and click volume based on your custom bidding criteria. It operates asynchronously using a standard queuing system that processes up to 100 tasks per API call and returns results either via poll requests or webhooks.

---

### Important Parameters

#### Required Request Parameters
*   `keywords` (array): A list containing up to 1,000 keywords. Each keyword can be a maximum of 80 characters or 10 words, and is automatically converted to lowercase.
*   `bid` (float): The maximum custom price you are willing to pay for an ad. Higher values level out account-specific variables and yield higher result metrics.
*   `match` (string): The keyword match-type. Allowed values are `exact`, `broad`, or `phrase`.

#### Key Optional Parameters
*   `location_code` (integer) / `location_name` (string): Specify targeted geographical locations (e.g., `2840` or `"London,England,United Kingdom"`). If omitted, worldwide results are retrieved.
*   `date_interval` (string): The forecasting window. Allowed values are `next_week`, `next_month` (default), or `next_quarter`. Alternatively, you can use `date_from` and `date_to` to specify exact custom dates.
*   `postback_url` (string): The callback URL. DataForSEO will send a compressed `gzip` POST request with task results to this address of your server upon completion.

---

### API Constraints

*   **Payload Limitations:** Each bulk POST call must contain a payload limit of no more than 100 tasks. A maximum rate limit of 2,000 global API calls per minute applies.
*   **Keyword Restrictions:** Keywords must not contain non-supported visual representations such as emojis or specific UTF-8 symbols.
*   **Webhooks Timeout:** When using `postback_url` or `pingback_url`, your server must respond within 10 seconds, otherwise the connection is aborted by timeout.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
