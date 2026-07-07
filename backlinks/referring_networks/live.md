---
type: Concept
title: Backlinks - Referring networks - Live
description: Documentation for Backlinks - Referring networks - Live
resource: https://docs.dataforseo.com/v3/backlinks/referring_networks/live
tags: [backlinks, referring_networks, live]
timestamp: 2026-07-05T18:54:20.809Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This endpoint provides a detailed, live overview of referring IP addresses and subnetworks pointing to a specified target domain, subdomain, or webpage. It returns aggregated backlink metrics, routing platforms, geographical distribution, and original domain ranks to help analyze a target's search engine footprint.

### Important Parameters

* **`target`** (string, Required): The destination domain, subdomain, or webpage configuration. Must exclude protocol prefixes (`https://`, `www.`) for domains, but requires absolute URLs for specific webpages.
* **`network_address_type`** (string, Optional): Specifies the network scale of the target data. Accepted values are `ip` (default) or `subnet`.
* **`limit`** (integer, Optional): The maximum number of returned networks (default: `100`, maximum: `1000`).
* **`filters`** (array, Optional): Filter criteria to narrow down network results (supports up to 8 logical filter operations, such as `["backlinks", ">", 100]`).
* **`backlinks_filters`** (array, Optional): Filters applied to the source backlinks before aggregations are calculated (e.g., `["dofollow", "=", true]`).
* **`exclude_internal_backlinks`** (boolean, Optional): Excludes links arriving from matching internal subdomains when set to `true` (default).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
