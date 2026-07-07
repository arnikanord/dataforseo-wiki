---
type: Concept
title: Domain analytics - Technologies - Domains by technology - Live
description: Documentation for Domain analytics - Technologies - Domains by technology - Live
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/domains_by_technology/live
tags: [domain_analytics, technologies, domains_by_technology, live]
timestamp: 2026-07-05T18:30:30.929Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](../overview.md) · [domain analytics overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Domains by Technology API

This live endpoint retrieves lists of domains that use specific technologies, returning their technology profiles, location, language, and contact metrics. It is designed to provide immediate, up-to-date domain analysis based on selected technical stacks and targeted keywords.

#### Endpoint
`POST https://api.dataforseo.com/v3/domain_analytics/technologies/domains_by_technology/live`

#### Core Parameter Requirements
*   **Target Selection Constraint**: You must specify at least one target parameter from the following:
    *   `technology_paths` *(Array)*: Specific technology group and category combinations (e.g., `[{"path": "content.cms","name": "wordpress"}]`). Max 10.
    *   `groups` *(Array)*: Technology group IDs (e.g., `["sales", "marketing"]`). Max 10.
    *   `categories` *(Array)*: Technology category IDs (e.g., `["crm"]`). Max 10.
    *   `technologies` *(Array)*: Direct technology names (e.g., `["Nginx"]`). Max 10.
    *   `keywords` *(Array)*: Domain metadata keywords (domain title, description, or meta keywords). Max 10.

#### Constraints & Optional Parameters
*   **Filters**: Support for up to 8 logical filter criteria (`and` / `or` conditions) utilizing standard logic operators (`=`, `>`, `in`, `like`, etc.).
*   **Sorting (`order_by`)**: Max 3 sorting rules from allowed fields (e.g., `["last_visited,desc", "domain_rank,desc"]`).
*   **Result Limits**: `limit` defaults to `100` (maximum of `10,000`).
*   **Pagination Constraints**: The numeric offset limit is `9,999` (with a combined `limit` + `offset` maximum of `10,000`). Querying beyond 10,000 results requires using the system-provided `offset_token`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
