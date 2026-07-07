---
type: Concept
title: Dataforseo labs - Google - Domain metrics by categories - Live
description: Documentation for Dataforseo labs - Google - Domain metrics by categories - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/domain_metrics_by_categories/live
tags: [dataforseo_labs, google, domain_metrics_by_categories, live]
timestamp: 2026-07-05T18:39:56.430Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves historical ranking and traffic metrics for domains discovered within specified categories under target locations and languages. It provides comparative datasets across two custom timeframes, measuring changes in organic search, paid search, featured snippets, and local pack performance.

---

### Important Request Parameters
* **`categories`** *(array of strings, required)*: The target product or industry categories to filter domains by.
* **`location_code`** *(integer, required)*: Unique identifier representing the target geographic location for performance analysis.
* **`language_code`** *(string, required)*: Code identifying the target language of the search engine results.

---

### Important Response Parameters & Constraints
* **`tasks`** *(array)*: Contains processing metadata, including task execution costs, status codes (range 10000–60000), and transactional `UUID` identifiers.
* **`metrics_history`** *(object)*: Contains two historical date objects (`$date_1` as the more recent date, and `$date_2` as the older date structured as `YYYYMM` strings) providing detailed visibility into:
  * **`organic` / `paid` / `featured_snippet` / `local_pack`** *(objects)*: Aggregated metrics group tracking search performance.
  * **`pos_1` to `pos_91_100`** *(integers)*: Distribution of rankings across discrete SERP position tiers.
  * **`etv`** *(float)*: Estimated Traffic Volume, calculated as CTR multiplied by keywords' search volumes.
  * **`estimated_paid_traffic_cost`** *(float)*: Equivalent PPC cost to drive the organic traffic volume.
* **`metrics_difference`** *(object)*: Represents the mathematical delta calculated by subtracting the earlier date's benchmarks (`$date_2`) from the later date's metrics (`$date_1`) to show historical growth or decay.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
