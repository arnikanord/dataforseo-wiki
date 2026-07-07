---
type: Concept
title: Serp - Google - Images - Task get - Advanced
description: Documentation for Serp - Google - Images - Task get - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/images/task_get/advanced
tags: [serp, google, images, task_get, advanced]
timestamp: 2026-07-05T17:23:36.916Z
---
<!-- AUTO:breadcrumbs -->
Up: [images overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Images SERP Advanced API

This API endpoint retrieves complete and structured search engine results page (SERP) data from Google Images using a previously post-created task identifier. The response contains deep imagery metadata, related carousel entities, refinement filters, and historical task tracking parameters without extra charges during the retrieval period.

---

### Request Details
*   **Method**: `GET`
*   **URL**: `https://api.dataforseo.com/v3/serp/google/images/task_get/advanced/$id`

---

### Key Parameters and Constraints

#### Path Parameter
*   **`id`** *(string, Required)*: A unique task identifier in the [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier) format. Must be called within **30 days** of task creation.

#### Important Response Fields
*   **`tasks.status_code`** *(integer)*: Standardized status code of the generated task (ranging from 10000 to 60000).
*   **`tasks.result.items`** *(array)*: Contains SERP elements based on specific parsed structured formats:
    *   **`type='images_search'`**: Returns image metadata including `source_url` (original image URL), `encoded_url` (Google cached URL), and `alt` tags.
    *   **`type='carousel'`**: Returns mapped keywords under the image category list with sub-entities (`carousel_element`).
    *   **`type='related_searches'`**: Maps related query recommendations from the SERP.
*   **`tasks.result.refinement_chips`** *(object)*: Returns search refinement pills containing customized option titles and search variables encoded inside search URLs.

#### Constraints
*   **`rectangle` Property**: Always payloaded as `null` since the `calculate_rectangles` parameter is currently unsupported for this search engine type.
*   **No Charge Window**: Getting the results of ready tasks within **30 days** of creation is free (the transaction cost is charged solely upon posting the initial task).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
