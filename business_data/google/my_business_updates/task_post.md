---
type: API Endpoint
title: Business data - Google - My business updates - Task post
description: Documentation for Business data - Google - My business updates - Task post
resource: https://docs.dataforseo.com/v3/business_data/google/my_business_updates/task_post
tags: [business_data, google, my_business_updates, task_post]
timestamp: 2026-07-05T19:21:40.717Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Endpoint Information
* **Endpoint:** `POST https://api.dataforseo.com/v3/business_data/google/my_business_updates/task_post`
* **Content-Type:** `application/json` (UTF-8)

### Description
This endpoint submits tasks to retrieve the latest Google My Business updates for specific businesses directly from Google SERP based on customized location and language parameters. Users can track the status and retrieve results of these tasks using their unique returned task identifiers or via real-time postback and pingback URLs.

### Important Parameters

#### Requester Fields (JSON Array, max 100 tasks/POST)
* **`keyword`** *(string, Required)*: The name of the local establishment (up to 700 characters). This field can also accept a Google `cid` or `place_id`.
* **`location_name`** *(string, Required if `location_code`/`location_coordinate` not specified)*: Full name of the search engine location (e.g., `"London,England,United Kingdom"`).
* **`location_code`** *(integer, Required if `location_name`/`location_coordinate` not specified)*: Unique search engine location code.
* **`location_coordinate`** *(string, Required if `location_name`/`location_code` not specified)*: GPS coordinates formatted as `"latitude,longitude,radius"` (e.g., `"53.476225,-2.243572,200"`).
* **`language_name`** *(string, Required if `language_code` not specified)*: Full name of the search engine language.
* **`language_code`** *(string, Required if `language_name` not specified)*: Search engine language code (e.g., `"en"`).
* **`depth`** *(integer, Optional)*: Parsing depth for the number of updates (Google maximum is `4490`; default is `10`; multiples of ten recommended).
* **`priority`** *(integer, Optional)*: Execution tier (`1` for normal, `2` for high priority).
* **`postback_url` / `pingback_url`** *(string, Optional)*: Callback URLs used to deliver task results or notifications on completion.

### Constraints
* **Rate Limits:** Maximum of 2,000 API calls per minute, with a limit of 100 tasks package-size per individual POST call. Exceeding 100 tasks inside a post payload triggers a `40006` error.
* **Timeout Limits:** Callback servers specified via `postback_url`/`pingback_url` must respond within 10 seconds; otherwise, the connection is aborted, and tasks are deferred to the "Tasks Ready" queue.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
