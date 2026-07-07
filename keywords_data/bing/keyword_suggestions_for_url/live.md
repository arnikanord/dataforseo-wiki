---
type: Concept
title: Keywords data - Bing - Keyword suggestions for url - Live
description: Documentation for Keywords data - Bing - Keyword suggestions for url - Live
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/live
tags: [keywords_data, bing, keyword_suggestions_for_url, live]
timestamp: 2026-07-05T18:21:44.517Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint registers a live task to retrieve keyword suggestions from Bing Ads based on the content of a specified webpage. It returns a list of matching keywords and corresponding confidence scores in real-time, eliminating the need for separate POST and GET requests.

### Endpoint
`POST https://api.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/live`

### Key Request Parameters

| Parameter | Type | Required | Constraints / Description |
| :--- | :--- | :--- | :--- |
| `target` | string | **Yes** | Max 2000 characters. The target URL of the webpage to scan. |
| `language_name` | string | **Conditional** | Required if `language_code` is not set. Full name of the search engine language (e.g., `English`). |
| `language_code` | string | **Conditional** | Required if `language_name` is not set. Language code of the search engine (e.g., `en`). |
| `exclude_brands` | boolean | No | Excludes brand keywords from the results if set to `true`. |

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `result.keyword` | string | The suggested keyword parsed from the target webpage content. |
| `result.confidence_score` | float | A float value from `0.0` to `1.0` indicating the probability that the keyword matches a user search query. |

### Constraints
* **Rate Limits:** Up to 2000 API calls per minute.
* **Format:** All requests must be sent in JSON format (UTF-8 encoded) with Basic Authentication.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
