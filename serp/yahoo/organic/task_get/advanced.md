---
type: Concept
title: Serp - Yahoo - Organic - Task get - Advanced
description: Documentation for Serp - Yahoo - Organic - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/yahoo/organic/task_get/advanced
tags: [serp, yahoo, organic, task_get, advanced]
timestamp: 2026-07-05T17:52:15.237Z
---
<!-- AUTO:breadcrumbs -->
Up: [yahoo overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation defines the schema for retrieving advanced search engine results page (SERP) data from Yahoo, containing localized metadata, search result configurations, and organic listings. It parses diverse SERP features—including organic pages, ads, images, videos, recipes, hotels, and local packs—into structured JSON objects containing absolute ranking and layout coordinate parameters.

---

### Important Parameters & Constraints

* **`type`** (string, Required): Specifies the search engine type in a POST array.
* **`se_domain`** (string): The targeted Yahoo search engine domain.
* **`location_code`** (integer) / **`language_code`** (string): Define localized routing and language rules for the requested search task.
* **`datetime`** (string): Returned in the strict UTC format `yyyy-mm-dd hh-mm-ss +00:00`.
* **`item_types`** (array): Defines returned layout blocks; supported values include `organic`, `paid`, `images`, `video`, `local_pack`, `hotels_pack`, `shopping`, `recipes`, `featured_snippet`, `people_also_ask`, and `ai_overview`.
* **`rectangle`** (object): Demarcates Cartesian coordinates (`x`, `y`, `width`, `height`) but **always equals `null`** for Yahoo tasks as the `calculate_rectangles` parameter is currently unsupported.
* **`about_this_result`** / **`related_result`** (object/array): Feature is unavailable for the Yahoo search engine and **always returns `null`**.
* **`ai_overview`** (object): Real-time content of this element is currently **not available** in the Yahoo Organic SERP API.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [live · regular](../live/regular.md)
- [task get · html](html.md)
- [task get · regular](regular.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
