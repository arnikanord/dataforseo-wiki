---
type: Concept
title: Domain analytics - Whois - Overview - Live
description: Documentation for Domain analytics - Whois - Overview - Live
resource: https://docs.dataforseo.com/v3/domain_analytics/whois/overview/live
tags: [domain_analytics, whois, overview, live]
timestamp: 2026-07-05T18:31:55.718Z
---
<!-- AUTO:breadcrumbs -->
Up: [whois overview](../overview.md) · [domain analytics overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Domain Whois Overview API

This endpoint provides Whois data enriched with backlink statistics, organic/paid search rankings, and search traffic information for domains matching your specified parameters. It allows users to filter and sort live database results using a POST request.

*   **HTTP Method:** `POST`
*   **Endpoint:** `https://api.dataforseo.com/v3/domain_analytics/whois/overview/live`

#### Key Request Parameters & Constraints

*   **`limit`** (*integer*, optional): The maximum number of returned domains. Default is `100`; maximum value is `1000`.
*   **`offset`** (*integer*, optional): Offset in the results array. Default is `0`. Recommended only for retrieving up to 10,000 results; use `offset_token` for larger datasets.
*   **`offset_token`** (*string*, optional): Unique token used for subsequent paginated requests to safely retrieve over 100,000 results without timeout issues.
*   **`filters`** (*array*, optional): Filter conditions using operators like `regex`, `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`, `like`, and `not_like`. A maximum of **8 filters** can be applied in a single request.
*   **`order_by`** (*array*, optional): Sorting rules (e.g., `["metrics.organic.count,desc"]`). A maximum of **3 sorting rules** can be set. 
*   **`tag`** (*string*, optional): User-defined identifier, character limit is **255**.

#### Rate Limits & Format
*   **Format:** UTF-8 encoded JSON.
*   **Rate Limit:** Up to 2,000 API calls per minute.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
