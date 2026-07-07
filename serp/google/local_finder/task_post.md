---
type: API Endpoint
title: Serp - Google - Local finder - Task post
description: Documentation for Serp - Google - Local finder - Task post
resource: https://docs.dataforseo.com/v3/serp/google/local_finder/task_post
tags: [serp, google, local_finder, task_post]
timestamp: 2026-07-05T17:17:51.020Z
---
<!-- AUTO:breadcrumbs -->
Up: [local finder overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Local Finder SERP API allows you to set tasks to retrieve search engine results specific to a designated location, language, and device. Results can be retrieved using a unique task identifier or sent directly to your server via pingback or postback URLs.

---

### Important Parameters

#### Main Parameters
*   `keyword` (string, **Required**): The search term (up to 700 characters). Special characters must be properly encoded (e.g., `%2B` for `+` and `%25` for `%`).
*   `location_code` (integer, **Required** if `location_name` or `location_coordinate` is not specified): The unique search engine location code (e.g., `2840`).
*   `language_code` (string, **Required** if `language_name` is not specified): The unique search engine language code (e.g., `en`).
*   `depth` (integer, *Optional*): The parsing depth. Defaults to `20` for `$desktop` (max `500`) and `10` for `$mobile` (max `350`).
*   `device` (string, *Optional*): Device type to return results for. Values: `desktop` (default), `mobile`.
*   `postback_data` (string, **Required** if `postback_url` is specified): The structure format of the returned results. Values: `advanced`, `html`.

#### Additional Parameters
*   `location_name` (string, **Required** if `location_code` or `location_coordinate` is not specified): Full name of the search location (e.g., `London,England,United Kingdom`).
*   `language_name` (string, **Required** if `language_code` is not specified): Full name of the language (e.g., `English`).
*   `location_coordinate` (string, **Required** if `location_name` or `location_code` is not specified): Location coordinates formatted as `"latitude,longitude,zoom"` (e.g., `52.6178549,-155.352142,18z`).

---

### Constraints
*   **Request Method**: Must use `POST` with JSON-formatted data (UTF-8 encoded).
*   **Rate Limits**: Maximum of 2,000 API calls per minute, with a limit of 100 tasks per single POST call. Tasks in excess of the 100 limit will return error `40006`.
*   **Billing structure**: Highly dependent on selected device depth; accounts are billed per SERP containing up to 20 results for desktop and 10 results for mobile.
*   **Execution Priorities**: Offers `1` (normal priority, default) and `2` (high priority, extra charge).
*   **Webhook Timeout**: Your target postback/pingback server must respond within 10 seconds, otherwise the connection will abort and the task moves to the 'Tasks Ready' queue.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
