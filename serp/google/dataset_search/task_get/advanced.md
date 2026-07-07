---
type: Concept
title: Serp - Google - Dataset search - Task get - Advanced
description: Documentation for Serp - Google - Dataset search - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/dataset_search/task_get/advanced
tags: [serp, google, dataset_search, task_get, advanced]
timestamp: 2026-07-05T17:29:24.616Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset search overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The **Get Google Dataset Search Advanced Results** endpoint retrieves deep, structured SERP data from Google Dataset Search using a previously posted task's unique ID. It enables developers to extract comprehensive dataset metadata, including authors, file formats, licenses, and scholarly citations, within 30 days of posting the task.

### Key Constraints & Parameters

* **`id`** (Path Parameter | String | Required): The unique task identifier formatted as a UUID (e.g., `02261816-2027-0066-0000-c27d02864073`).
* **Time Limit**: Results are stored and accessible at no extra cost for **30 days** after the task is posted.
* **Sandbox Endpoint Available**: Developers can use a zero-cost sandbox URL with a dummy UUID (`00000000-0000-0000-0000-000000000000`) for testing payload structure.

### Essential Output Fields

* **`tasks_error`** (Integer): Indicator of whether the requested task failed or returned errors.
* **`result.items`** (Array): List of found elements, where each item's type is typically `dataset`.
* **`result.items[].dataset_id`** (String): Unique identifier of the dataset in Google's index.
* **`result.items[].scholarly_citations_count`** (Integer): The count of academic publications citing the dataset.
* **`result.items[].dataset_providers`** (Array): The institutions hosting or providing the dataset.
* **`result.items[].formats`** (Array): File extension formats (e.g., `csv`, `zip`) and sizes.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
