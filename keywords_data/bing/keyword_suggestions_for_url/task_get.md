---
type: Concept
title: Keywords data - Bing - Keyword suggestions for url - Task get
description: Documentation for Keywords data - Bing - Keyword suggestions for url - Task get
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/task_get
tags: [keywords_data, bing, keyword_suggestions_for_url, task_get]
timestamp: 2026-07-05T18:21:31.125Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves keyword suggestions derived from the content analysis of a specified webpage URL via Bing Ads. It returns a prioritized list of relevant keywords alongside confidence scores representing their likelihood of matching real user search queries.

---

### Request Details
*   **Method:** `GET`
*   **Endpoint:** `https://api.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/task_get/$id`

---

### Key Parameters and Constraints

#### Path Parameter
*   **`id`** *(string, Required)*: A unique task identifier in UUID format. Tasks must be retrieved within 30 days of creation.

#### Response Fields (Key Results)
*   **`tasks[].result`** *(array)*: Contains the payload of recommended keywords, sorted in descending order of their confidence scores.
    *   **`keyword`** *(string)*: The suggested search term.
    *   **`confidence_score`** *(float)*: Probability score ranging from `0.0` to `1.0` indicating the matching strength of the keyword to user searches.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
