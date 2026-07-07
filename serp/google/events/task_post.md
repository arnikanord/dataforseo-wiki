---
type: API Endpoint
title: Serp - Google - Events - Task post
description: Documentation for Serp - Google - Events - Task post
resource: https://docs.dataforseo.com/v3/serp/google/events/task_post
tags: [serp, google, events, task_post]
timestamp: 2026-07-05T17:21:36.223Z
---
<!-- AUTO:breadcrumbs -->
Up: [events overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API allows you to set tasks to retrieve search result data from Google Events Search for specific keywords and locations. It runs exclusively in the English language and processes requests asynchronously with optional webhook support.

### **Important Parameters**

* **`keyword`** *(string, Required)*: The search term for Google Events (maximum 700 characters).
* **`location_code` / `location_name` / `location_coordinate`** *(Required)*: One of these parameters must be provided to determine the search location.
* **`language_code` / `language_name`** *(string, Optional)*: Defines the search language; defaults to the chosen location's local official language.
* **`postback_url`** *(string, Optional)*: Required with `postback_data` set to `"advanced"`, if you want payload results sent directly to your server upon completion.
* **`date_range`** *(string, Optional)*: Filters events by time ranges such as `today`, `tomorrow`, `week`, `month`, etc.

### **Constraints**

* **Payload Limits**: Supports up to 2,000 API calls per minute, with a limit of 100 tasks per single POST request payload. 
* **OS & Language**: The API is restricted exclusively to English language search results and supports only desktop agents (`windows` or `macos`).
* **Depth Limitation**: Parsing depth can range between 1 and 700; however, accounts are billed per SERP containing up to 10 results.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
