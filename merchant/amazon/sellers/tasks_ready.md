---
type: API Endpoint
title: Merchant - Amazon - Sellers - Tasks ready
description: Documentation for Merchant - Amazon - Sellers - Tasks ready
resource: https://docs.dataforseo.com/v3/merchant/amazon/sellers/tasks_ready
tags: [merchant, amazon, sellers, tasks_ready]
timestamp: 2026-07-05T19:03:15.905Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Amazon Sellers Completed Tasks API

The **Tasks Ready** endpoint retrieves a list of completed, uncollected tasks for the Amazon Sellers API when using the standard queue method without a predefined `postback_url`. This allows users to obtain task IDs (UUIDs) for finished jobs and then fetch the actual results using the corresponding results retrieval endpoint.

#### Important Constraints & Limitations
* **Rate Limits:** Up to **20 API calls per minute**.
* **Task Storage:** Tasks remain available for extraction for **3 days** after completion if they have not been collected.
* **Size Limits:** Each API call returns up to **1,000 completed tasks**.
* **Postback Exclusion:** If a `postback_url` was specified during task creation, completed tasks will not appear in this list unless the callback attempt failed (returning an HTTP status code outside of the `200-300` range).
* **Volume Recommendation:** Not recommended for high-volume integrations requiring more than 1,000 tasks per minute; use pingbacks/postbacks instead.

#### Critical Response Fields
* **`tasks.id`** *(string, UUID)*: The unique identifier of the task created in the DataForSEO system.
* **`result.id`** *(string, UUID)*: The unique task identifier of the completed task ready for collection.
* **`result.endpoint_advanced`** *(string)*: The specific URL endpoint path to collect results for the completed Amazon Sellers Advanced task.
* **`result.endpoint_html`** *(string)*: The specific URL endpoint path to collect HTML-formatted results.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task post](task_post.md)
<!-- /AUTO:sibling-links -->
