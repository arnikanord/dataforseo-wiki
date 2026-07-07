---
type: Concept
title: On page - Lighthouse - Task get - Json
description: Documentation for On page - Lighthouse - Task get - Json
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/task_get/json
tags: [on_page, lighthouse, task_get, json]
timestamp: 2026-07-05T18:52:10.413Z
---
<!-- AUTO:breadcrumbs -->
Up: [lighthouse overview](../overview.md) · [on page overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves the performance, accessibility, SEO, and compliance metrics of a webpage calculated via Google’s open-source Lighthouse engine. To fetch these results, you must provide the unique task identifier generated during the initial POST request.

---

### Important Parameters

* **`id`** *(string, path parameter, **Required**)*: The unique 36-character task identifier in UUID format (e.g., `07131248-1535-0216-1000-17384017ad04`) returned in the response of the Task POST request.

---

### Constraints

* **Task ID Validity**: You must use a valid, pre-existing task ID that has finished processing to retrieve the audited data.
* **Audit Name Resolution**: For audits containing a slash (`/`) in their name, search the `audits` response object using only the last word after the slash.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · json](../live/json.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
