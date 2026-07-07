---
type: API Endpoint
title: Serp - Yahoo - Organic - Tasks ready
description: Documentation for Serp - Yahoo - Organic - Tasks ready
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/tasks_ready
tags: [serp, yahoo, organic, tasks_ready]
timestamp: 2026-07-05T17:51:55.737Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Tasks Ready** endpoint provides a list of completed, uncollected SERP API tasks that were submitted without a `postback_url` (or where the postback delivery failed). It allows users to obtain unique task IDs which can subsequently be used to fetch the actual SEO results.

### Endpoint Structure

*   **Search Engine Specific:** `GET https://api.dataforseo.com/v3/serp/$se/tasks_ready`
*   **Yahoo Organic Specific:** `GET https://api.dataforseo.com/v3/serp/yahoo/organic/tasks_ready`
*   **Global SERP Ready:** `GET https://api.dataforseo.com/v3/serp/tasks_ready`

### Important Constraints & Parameters

*   **Rate Limits:** Maximum of **20 API calls per minute**.
*   **Payload Size:** Returns up to **1,000 tasks** per API call.
*   **Data Retention:** Tasks remain on the list for a maximum of **3 days** (72 hours) after completion if they have not been collected.
*   **Postback Exclusion:** Tasks configured with a `postback_url` will not appear in this list unless your server failed to receive the pingback (returned an HTTP status code outside the `200-300` range).
*   **$se Parameter:** A dynamic path parameter used to specify the search engine name (e.g., `yahoo`).

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [live · regular](live/regular.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
