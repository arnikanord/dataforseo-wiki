---
type: Concept
title: Serp - Google - Dataset info - Overview
description: Documentation for Serp - Google - Dataset info - Overview
resource: https://docs.dataforseo.com/v3/serp/google/dataset_info/overview
tags: [serp, google, dataset_info, overview]
timestamp: 2026-07-05T17:29:51.318Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Dataset Info API retrieves detailed information, such as content metadata, authors, licenses, and descriptions, from the Google Dataset search engine based on a specified dataset ID. Operating exclusively on desktop, it offers instant real-time data via the Live method or more cost-effective queue-based processing via the Standard method.

### Important Parameters
* **`dataset_id`** (Required): The unique identifier of the target Google dataset.
* **`os`** (Optional): Specifies the operating system for the SERP results; only `Windows` and `macOS` are supported.
* **`postback_url`** (Optional): An endpoint URL where the API will automatically send the payload results once the task is completed.
* **`pingback_url`** (Optional): An endpoint URL that receives a notification ping once the task execution is finished.

### Constraints
* **Device Limit:** Results are strictly limited to `desktop` user agents.
* **Rate Limits:** Users can send a maximum of 2,000 combined POST and GET API calls per minute.
* **Payload Limit:** Each POST request is limited to a maximum of 100 tasks.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
