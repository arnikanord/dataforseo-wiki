---
type: API Endpoint
title: Keywords data - Google ads - Keywords for keywords - Task post
description: Documentation for Keywords data - Google ads - Keywords for keywords - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/keywords_for_keywords/task_post
tags: [keywords_data, google_ads, keywords_for_keywords, task_post]
timestamp: 2026-07-05T18:12:24.239Z
---
<!-- AUTO:breadcrumbs -->
Up: [google ads overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to submit tasks to retrieve relevant keyword suggestions and key metrics compiled from Google Ads based on up to 20 seed terms. It supports standard (asynchronous) data retrieval, featuring up to 4 years of historical data and returning up to 20,000 suggestions per request.

### Important Parameters

* **`keywords`** (Array of Strings, **Required**): An array containing 1 to 20 target seed keywords; maximum character length per keyword is 80.
* **`target`** (String, Optional): A target website or URL to obtain keyword recommendations relevant to that web property.
* **`location_name` / `location_code` / `location_coordinate`** (String/Integer/String, Optional): Geographic targeting options. Only one geographical parameter may be defined per task payload.
* **`language_name` / `language_code`** (String, Optional): Language targeting parameters for Google Ads suggestions.
* **`date_from` / `date_to`** (String, Optional): The date range filter formatted as `"yyyy-mm-dd"` (supports data up to 4 years prior).
* **`postback_url` / `pingback_url`** (String, Optional): Webhook URLs used to deliver the payload or send a completion notification once the asynchronously processed task is ready.

### Constraints

* **Rate Limits:** Maximum of 2,000 API calls per minute.
* **Payload Size:** Do not exceed 100 tasks per individual POST request (additional tasks will yield error `40006`).
* **Characters:** Special characters, UTF symbols, and emojis are unsupported inside the `keywords` array.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
