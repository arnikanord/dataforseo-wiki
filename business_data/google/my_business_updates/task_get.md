---
type: Concept
title: Business data - Google - My business updates - Task get
description: Documentation for Business data - Google - My business updates - Task get
resource: https://docs.dataforseo.com/v3/business_data/google/my_business_updates/task_get
tags: [business_data, google, my_business_updates, task_get]
timestamp: 2026-07-05T19:22:17.011Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google My Business Updates API retrieves the content of posts publicly shared by a business entity on its Google My Business profile. Results are specific to specified parameters like Client ID (`cid`), keyword, location, and language, and can be retrieved using a unique task identifier.

---

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `id` | String | **Yes** | The unique task identifier in [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format used to retrieve the task results. |

---

### Constraints & Rules
* **Format:** The task identifier (`id`) must be a valid, unique UUID.
* **Pricing & Retention:** Account charges are applied only for setting up the task. Once created, the results can be requested for free within a **30-day** window, after which they are no longer available.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
