---
type: Concept
title: Dataforseo labs - Google - Domain intersection - Live
description: Documentation for Dataforseo labs - Google - Domain intersection - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/domain_intersection/live
tags: [dataforseo_labs, google, domain_intersection, live]
timestamp: 2026-07-05T18:33:56.323Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves intersecting keyword metrics and SERP data shared between two target domains. It provides deep SEO insights including search volume trends, clickstream-based distribution metrics, and detailed rank history for comparative domain analysis.

---

### Important Parameters

* **`tasks`** (array): Array containing targeted query parameters.
  * **`id`** (string): Unique task identifier in UUID format.
  * **`target1`** (string): First target domain defined in the request.
  * **`target2`** (string): Second target domain defined in the request.
* **`items`** (array): Array containing returned results for overlapping keywords.
  * **`keyword_data`** (object): Contains core keyword details (`keyword`, metrics, difficulty, and search intent).
  * **`first_domain_serp_element`** (object): SERP information showing how `target1` ranks for the keyword.
  * **`second_domain_serp_element`** (object): SERP information showing how `target2` ranks for the keyword.

---

### Constraints & Validation Rules

* **System Status Codes**: Expected values range strictly from `10000` to `60000`.
* **Competition Metric**: Bound between `0` and `1` (inclusive), based on Google Ads data.
* **Competition Level**: String restricted to `LOW`, `MEDIUM`, `HIGH`, or `null`.
* **Keyword Difficulty**: Logarithmic scale integer ranging from `0` to `100`.
* **Date Formats**: All timestamp fields (such as `last_updated_time`) strictly use UTC format: `yyyy-mm-dd hh-mm-ss +00:00`.
* **Optional Data Flags**: 
  * `clickstream_keyword_info` is returned only when request parameter `include_clickstream_data` is set to `true`.
  * `serp_info` is returned only when request parameter `include_serp_info` is set to `true`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
