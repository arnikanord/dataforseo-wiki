---
type: API Endpoint
title: Keywords data - Bing - Keywords for site - Tasks ready
description: Documentation for Keywords data - Bing - Keywords for site - Tasks ready
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keywords_for_site/tasks_ready
tags: [keywords_data, bing, keywords_for_site, tasks_ready]
timestamp: 2026-07-05T18:18:25.716Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Get ‘Keywords For Site’ Completed Tasks

This endpoint retrieves a list of completed, uncollected task IDs for Bing Keywords For Site requests that were submitted without a `postback_url`. It allows users to track task status and retrieve the completed task UUIDs required to fetch the final results via the 'Task GET' endpoint.

### Important Parameters & Response Fields

*   **Authentication (Header):** `Authorization: Basic [credentials]` (Required using DataForSEO API credentials).
*   **tasks (Response Array):** Contains the main payload of metadata including status codes, task costs, and results execution details.
*   **result.id (Response String [UUID]):** The unique target task identifier used to fetch the final dataset.
*   **result.endpoint (Response String):** The specific URL path required for collecting the results of the completed task.

### Constraints & Limitations

*   **Rate Limits:** Up to 20 API calls per minute.
*   **Data Limit:** Each endpoint call returns a maximum of 1,000 tasks completed within the previous 3 days.
*   **Data Retention:** Tasks remain on the list until collected, or are automatically removed 3 days after completion.
*   **Postback Exception:** Tasks containing a defined `postback_url` will not appear in this list unless the postback request to your server failed (returned HTTP status `< 200` or `> 300`).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
