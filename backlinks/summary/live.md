---
type: Concept
title: Backlinks - Summary - Live
description: Documentation for Backlinks - Summary - Live
resource: https://docs.dataforseo.com/v3/backlinks/summary/live
tags: [backlinks, summary, live]
timestamp: 2026-07-05T18:53:14.220Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint provides a comprehensive overview of backlinks data and aggregated metrics for a specified domain, subdomain, or webpage. Key results include the target's rank, backlink and referring domain counts, spam scores, and categorization by top-level domains, attributes, and platform types.

### Important Parameters

* **`target`** (string, **Required**): The domain, subdomain (specified without `https://` and `www.`), or webpage (absolute URL including `http://` or `https://`) to analyze.
* **`include_subdomains`** (boolean, Optional): Indicates if the target's subdomains will be included in the search. Defaults to `true`.
* **`internal_list_limit`** (integer, Optional): Sets the maximum number of elements returned within top-level domains, attributes, and platform type arrays. Defaults to `10` (maximum `1000`).
* **`backlinks_status_type`** (string, Optional): Filters backlinks by status. Accepted values are `all`, `live` (default), or `lost`.
* **`backlinks_filters`** (array, Optional): Filters the initial backlinks dataset using specific evaluation rules (e.g., `["dofollow", "=", true]`).

### Constraints

* **Rate Limits**: Supports a maximum of 2,000 API calls per minute; concurrently active requests cannot exceed 30.
* **Encoding**: All POST payloads must be submitted in JSON format with UTF-8 encoding.
* **Character limits**: The optional user-defined `tag` parameter has a maximum restriction of 255 characters.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
