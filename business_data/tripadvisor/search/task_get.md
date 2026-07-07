---
type: Concept
title: Business data - Tripadvisor - Search - Task get
description: Documentation for Business data - Tripadvisor - Search - Task get
resource: https://docs.dataforseo.com/v3/business_data/tripadvisor/search/task_get
tags: [business_data, tripadvisor, search, task_get]
timestamp: 2026-07-05T19:30:44.917Z
---
<!-- AUTO:breadcrumbs -->
Up: [tripadvisor overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint retrieves details of business listings from Tripadvisor search results based on a task ID generated from a previously set search POST request. The returned data contains structured details about local businesses matching the initial search criteria, including names, ratings, pricing, categories, and custom task-tracking metadata.

### **Important Parameters**

* **`id`** (Path Parameter, String, Required)  
  A unique task identifier in UUID format. It allows you to fetch results for up to 30 days after the task is created.
  
* **`check_url`** (Response Field, String)  
  A direct URL to the live Tripadvisor results page used to manually verify the accuracy of the retrieved data.

* **`items`** (Response Array, Object)  
  An array containing individual search listings, with key fields such as:
  * `title`: Name of the business.
  * `url_path`: Tripadvisor page path used to collect business reviews.
  * `rating`: Nested details including `value` (out of 5) and `votes_count`.

---

### **Constraints**

* **Task Validity Link:** Search results are cached and can be retrieved free of charge for only **30 days** after setting the task.
* **Format Requirement:** The `id` parameter must strictly adhere to the standard **UUID** format.
* **Sandbox Testing:** Sandbox requests must use the dummy ID `00000000-0000-0000-0000-000000000000` to avoid account charges.

<!-- AUTO:sibling-links -->
## Related methods

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
