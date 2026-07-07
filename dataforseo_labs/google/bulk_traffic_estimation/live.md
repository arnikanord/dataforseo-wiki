---
type: Concept
title: Dataforseo labs - Google - Bulk traffic estimation - Live
description: Documentation for Dataforseo labs - Google - Bulk traffic estimation - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/bulk_traffic_estimation/live
tags: [dataforseo_labs, google, bulk_traffic_estimation, live]
timestamp: 2026-07-05T18:35:44.539Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bulk Traffic Estimation API

This endpoint provides estimated monthly traffic volumes (organic, paid, featured snippet, and local pack) for up to 1,000 domains, subdomains, or webpages. Traffic volume is estimated using click-through rates (CTR) and historical search volumes for matching keywords.

#### Key Parameters

*   `targets` *(array, Required)*: An array of up to 1,000 target domains, subdomains, or webpages. Domains and subdomains must exclude protocol prefixes (`https://`, `www.`), whereas full webpage URLs must include absolute paths (e.g., `https://example.com/page`).
*   `location_code` / `location_name` *(integer / string, Optional)*: The target search location; omit both fields to fetch pooled data from all available locations.
*   `language_code` / `language_name` *(string, Optional)*: The target language of the keywords; omit both fields to fetch pooled data from all available languages.
*   `item_types` *(array, Optional)*: Filter search types of estimation. Options include `"organic"`, `"paid"`, `"featured_snippet"`, and `"local_pack"`. Defaults to `["organic", "paid"]`.

#### Constraints & Limit Rules

*   **API Protocol**: Content must be sent in JSON format (UTF-8 encoding) via a POST request.
*   **Rate Limits**: Maximum 2,000 API calls per minute; no more than 30 concurrent requests are allowed.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
