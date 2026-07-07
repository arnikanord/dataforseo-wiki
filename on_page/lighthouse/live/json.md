---
type: Concept
title: On page - Lighthouse - Live - Json
description: Documentation for On page - Lighthouse - Live - Json
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/live/json
tags: [on_page, lighthouse, live, json]
timestamp: 2026-07-05T18:52:39.203Z
---
<!-- AUTO:breadcrumbs -->
Up: [lighthouse overview](../overview.md) · [on page overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to run live, real-time Google Lighthouse audits on specified web pages to analyze their performance and structural characteristics. It delivers the audit results directly in JSON format, supporting configurations for both desktop and mobile environments.

### Important Parameters

* **`url`** *(string, Required)*: The absolute URL of the web page you want to audit (e.g., `https://dataforseo.com`).
* **`for_mobile`** *(boolean, Required)*: Specifies the device emulation for the audit. Set to `true` to run a mobile audit, or `false` for a desktop audit.
* **`tag`** *(string, Optional)*: A custom identifier/tag to help you filter and group your API tasks.

### Constraints

* **Rate Limit/Batching**: You can send a maximum of **100 elements** (tasks) per single POST request.
* **Payload Format**: The request payload must be sent as a JSON array containing task object(s). 
* **Authentication**: Requires HTTP Basic Authentication using your DataForSEO API credentials.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · json](../task_get/json.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
