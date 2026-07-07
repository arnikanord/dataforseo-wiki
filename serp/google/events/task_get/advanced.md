---
type: Concept
title: Serp - Google - Events - Task get - Advanced
description: Documentation for Serp - Google - Events - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/events/task_get/advanced
tags: [serp, google, events, task_get, advanced]
timestamp: 2026-07-05T17:22:00.941Z
---
<!-- AUTO:breadcrumbs -->
Up: [events overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Events SERP Advanced Results API

This API endpoint retrieves detailed Search Engine Results Page (SERP) data for Google Events using a unique task identifier. It allows users to access parsed event specifics—such as event dates, venue locations, and ticket URLs—for up to 30 days after posting a task.

#### **Endpoint URL**
`GET https://api.dataforseo.com/v3/serp/google/events/task_get/advanced/$id`

---

### **Important Parameters**

| Parameter | Type | In | Description |
| :--- | :--- | :--- | :--- |
| **`id`** | string | Path | **Required.** The unique task identifier in [UUID format](https://en.wikipedia.org/wiki/Universally_unique_identifier) generated when posting the task. |

---

### **Constraints & Rules**
* **Time Limit:** Task results are retained and accessible for retrieval for exactly **30 days** after the task is posted.
* **Pricing structure:** The account is charged only for posting the task; retrieving the results via this `GET` request is completely free.
* **Authentication:** Requires Basic Authentication using your DataForSEO API credentials (encoded in Base64).
* **Sandbox Testing:** A free, non-chargeable sandbox endpoint is available for testing with dummy data using the UUID `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
