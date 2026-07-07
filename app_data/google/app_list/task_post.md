---
type: API Endpoint
title: App data - Google - App list - Task post
description: Documentation for App data - Google - App list - Task post
resource: https://docs.dataforseo.com/v3/app_data/google/app_list/task_post
tags: [app_data, google, app_list, task_post]
timestamp: 2026-07-05T19:11:40.713Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [app data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to retrieve lists of mobile applications featured in the top charts on the Google Play platform, customized by collection, language, and geographic location. Tasks are submitted asynchronously via HTTP POST, and results can be retrieved using a unique task identifier or delivered automatically via webhook pingbacks/postbacks.

### Key Parameters

#### Required Parameters
* **`app_collection`** *(string)*: The target Google Play charts collection. Must be one of: `featured`, `topselling_paid`, `topselling_free`, `topselling_new_free`, `topselling_new_paid`, `topgrossing`, or `movers_shakers`.
* Location identifier (provide one of the following):
  * **`location_name`** *(string)*: Full name of the target location (e.g., `West Los Angeles,California,United States`).
  * **`location_code`** *(integer)*: Unique search engine location code (e.g., `9061121`).
* Language identifier (provide one of the following):
  * **`language_name`** *(string)*: Full name of the target language (e.g., `English`).
  * **`language_code`** *(string)*: Google language code (e.g., `en`).
* **`postback_data`** *(string)*: Required only if `postback_url` is specified. Must be either `advanced` or `html`.

#### Optional Parameters
* **`depth`** *(integer)*: Parsing depth (number of apps to return). Standard default is `100`; maximum allowed limit is `200`.
* **`app_category`** *(string)*: Filters results by category (e.g., `family`). *Note: Cannot be used if `app_collection` is set to `featured`.*
* **`age_rating`** *(string)*: Filters family apps by target age range (`ages_up_to_5`, `ages_6_8`, `ages_9_12`). *Note: Requires `"category": "family"`.*
* **`priority`** *(integer)*: Task priority. `1` is normal (default), and `2` is high priority (incurs additional charges).
* **`postback_url`** / **`pingback_url`** *(string)*: Webhook URLs for automatic delivery of payload and status notifications once execution completes.

---

### Constraints
* **Rate Limits**: Maximum of 2,000 API calls per minute.
* **Payload Limits**: Each POST call must contain a JSON array of no more than 100 task objects. High-volume requests exceeding this threshold will fail with error `40006`.
* **Financial Billing**: Accounts are billed in intervals of 100 results (e.g., defining a `"depth": 101` triggers billing for 200 results).
* **Network Timeout**: The destination postback/pingback server must respond within 10 seconds, or the connection will abort and the task will transfer to the "Tasks Ready" list.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
