---
type: Concept
title: Dataforseo labs - Google - Categories for domain - Live
description: Documentation for Dataforseo labs - Google - Categories for domain - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/categories_for_domain/live
tags: [dataforseo_labs, google, categories_for_domain, live]
timestamp: 2026-07-05T18:40:59.235Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint returns the product and service categories associated with a specified domain or subdomain, alongside corresponding Google SERP ranking and search traffic metrics. It breaks down visibility data across organic search, paid ads, featured snippets, and local pack results, while offering optional clickstream demographic insights.

---

### Important Parameters & Constraints

#### Request / Response Identifiers
*   **`tasks`** (array): Contains task objects including a unique UUID `id`, processing metadata, and the execution `cost`.
*   **`target`** (string): The specified target domain or subdomain queried in the POST request.
*   **`location_code`** (integer) & **`language_code`** (string): Geographic and language parameters used to constrain the search engine data.

#### Key Metrics & Objects
*   **`categories`** (array): Product and service categories matched to the domain (retrievable from [DataForSEO's taxonomy mapping](https://cdn.dataforseo.com/v3/categories/categories_dataforseo_labs_2023_10_25.csv)).
*   **`metrics`** (object): Houses comprehensive search performance data split into four core types:
    *   `organic`: Standard unpaid organic search data.
    *   `paid`: Pay-per-click (PPC) advertisement performance.
    *   `featured_snippet`: Positions won within Google's featured snippets.
    *   `local_pack`: Visibility within map-based local SERP integrations.
*   **`pos_1` to `pos_91_100`** (integer): Rank distribution buckets indicating the number of SERPs where the target ranks in specific position ranges.
*   **`etv`** (float): Estimated Traffic Volume, calculated as the CTR multiplied by the category keywords' search volume.

#### Clickstream Add-on Constraints
*   **`clickstream_etv`** (integer), **`clickstream_gender_distribution`** (object), and **`clickstream_age_distribution`** (object): These advanced traffic and demographic datasets are only returned if the request parameter `include_clickstream_data` is explicitly set to `true`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
