---
type: Concept
title: Dataforseo labs - Google - Competitors domain - Live
description: Documentation for Dataforseo labs - Google - Competitors domain - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/competitors_domain/live
tags: [dataforseo_labs, google, competitors_domain, live]
timestamp: 2026-07-05T18:33:48.225Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This API endpoint retrieves list of Google search engine competitors for a target domain based on intersecting organic and paid keywords. It returns detailed SEO metrics including search visibility distributions, organic/paid estimated traffic volumes (ETV), local pack rankings, featured snippet performances, and optional demographic clickstream data.

---

### Important Request Parameters & Constraints

*   `target` (string): **Required.** The main domain for which you want to find SEO competitors.
*   `location_code` (integer): **Required.** The unique location identifier to filter search engine competitor data.
*   `language_code` (string): **Required.** The language filter used for the keyword intersection analysis.
*   `include_clickstream_data` (boolean): **Optional.** Must be set to `true` to populate gender and age clickstream distribution objects (`clickstream_gender_distribution`, `clickstream_age_distribution`).

---

### Important Response Parameters

*   `tasks` (array): Contains metadata about the completed operation, including execution `time`, request `cost`, and the target `data` Echo.
    *   `id` (string): The task's unique tracking identifier in **UUID** format.
    *   `status_code` (integer): Status of the individual task, ranging from `10000` to `60000`.
    *   `result` (array): Contains competitive metrics.
        *   `total_count` (integer): The total number of relevant competitor domains available in the database.
        *   `items` (array): Competitor details.
            *   `domain` (string): The competitor domain name.
            *   `intersections` (integer): The number of shared/intersecting keywords between the target and this competitor.
            *   `full_domain_metrics` (object): Global search visibility and ranking distributions for the competitor across all its keywords.
            *   `metrics` (object): Shared search metrics representing the `target` domain's performance *only* on the intersected keywords.
            *   `competitor_metrics` (object): Shared search metrics representing the `competitor` domain's performance *only* on the intersected keywords.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
