---
type: Concept
title: Domain analytics - Technologies - Technologies
description: Documentation for Domain analytics - Technologies - Technologies
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/technologies
tags: [domain_analytics, technologies, technologies]
timestamp: 2026-07-05T18:29:06.422Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](overview.md) · [domain analytics overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This GET endpoint retrieves a comprehensive list of all supported web technologies indexed by the Domain Analytics Technologies API. The returned technologies are structured hierarchically by technology groups and categories to facilitate classification and lookup.

### Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/domain_analytics/technologies/technologies`

### Constraints & Important Parameters
* **Pricing & Billing:** Calling this endpoint is entirely free of charge (costs no credits).
* **Authentication:** Requires `Basic Authentication` using your DataForSEO API credentials (passed in the header).
* **Request Format:** Content Type must be `application/json`. No body parameters are required (`--data-raw ""` is accepted).
* **Response Payload structure:** 
    * `tasks`: Array containing API metadata, containing a `result` array.
    * `result[].groups`: Array of major technology pillars (e.g., `marketing`, `sales`).
    * `result[].groups[].categories`: Nested array of sub-categories containing paths and a nested `technologies` array mapping individual tech strings (e.g., `"Salesforce"`, `"CareCart"`).
