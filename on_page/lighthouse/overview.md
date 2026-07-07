---
type: Concept
title: On page - Lighthouse - Overview
description: Documentation for On page - Lighthouse - Overview
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/overview
tags: [on_page, lighthouse, overview]
timestamp: 2026-07-05T18:50:51.709Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The OnPage Lighthouse API leverages Google’s open-source Lighthouse engine to simulate web page performance on mid-tier mobile devices over 4G connections, delivering comprehensive page quality and audit data. Integration is supported via standard asynchronous POST/GET tasks, real-time "Live" endpoints, or automated webhook notifications (pingbacks/postbacks).

### Key Parameters
* **`url`** *(string, required)*: The URL of the web page to be crawled and analyzed.
* **`audits`** *(array, optional)*: A list of specific audit titles to filter and return in the results.
* **`categories`** *(array, optional)*: Lighthouse categories to evaluate, which return overall scores and references to member audits.
* **`pingback_url` / `postback_url`** *(string, optional)*: Callback URLs used to receive asynchronous status notifications or payload results upon task completion.

### Constraints
* **Rate Limits**: Maximum of 2,000 API calls per minute.
* **Batch Limits**: A maximum of 100 tasks can be sent per individual POST request.
* **Concurrency**: A maximum of 30 simultaneous active requests are allowed.
* **Data Format**: Lighthouse report results are currently delivered strictly in JSON format.

<!-- AUTO:child-links -->
## Pages in this section

- [audits](audits.md)
- [languages](languages.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [versions](versions.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
