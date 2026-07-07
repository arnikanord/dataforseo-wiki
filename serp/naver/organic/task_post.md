---
type: API Endpoint
title: Serp - Naver - Organic - Task post
description: Documentation for Serp - Naver - Organic - Task post
resource: https://docs.dataforseo.com/v3/serp/naver/organic/task_post
tags: [serp, naver, organic, task_post]
timestamp: 2026-07-05T17:55:46.023Z
---
<!-- AUTO:breadcrumbs -->
Up: [naver overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Naver Organic SERP API

The Naver Organic SERP API allows you to programmatically submit search engine result page (SERP) scraping tasks for the Naver search engine. You can submit up to 100 tasks per POST request to retrieve organic search engine listings based on user-defined keywords, devices, and parsing depth.

---

### Important Parameters

*   **`keyword`** *(string, Required)*: The search query (up to 700 characters). Special characters must be properly encoded (e.g., `+` as `%2B`, `%` as `%25`).
*   **`priority`** *(integer, Optional)*: Task priority. Use `1` representing normal execution (default) or `2` for high priority (faster execution with additional charges).
*   **`depth`** *(integer, Optional)*: The number of results to scrape. Default is `15`, with a maximum value of `700`.
*   **`device`** /(**`os`**)* *(string, Optional)*: Targets specific screen and operating system profiles. Devices can be `desktop` (OS: `windows`, `macos`) or `mobile` (OS: `android`, `ios`).
*   **`postback_url`** / **`pingback_url`** *(string, Optional)*: Rest Callback delivery triggers. Specifying `postback_url` also requires setting **`postback_data`** (`regular`, `advanced`, `html`).

---

### Constraints

*   **Payload Size Limits**: Each POST request is limited to a maximum of 100 tasks. The API rate limit has a threshold of 2,000 requests per minute.
*   **Billing/Costing Structure**: Billing is calculated based on the number of SERP pages scraped. Specifying a `depth` over `15` or enabling high `priority` execution incurs additional charges.
*   **Response Timeout**: If self-hosted callback endpoints (`postback_url` or `pingback_url`) do not respond within 10 seconds, the delivery attempts are canceled, and tasks must be manually pulled from the "Tasks Ready" endpoint.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
