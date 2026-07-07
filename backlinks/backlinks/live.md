---
type: Concept
title: Backlinks - Backlinks - Live
description: Documentation for Backlinks - Backlinks - Live
resource: https://docs.dataforseo.com/v3/backlinks/backlinks/live
tags: [backlinks, backlinks, live]
timestamp: 2026-07-05T18:53:31.029Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves a detailed list of live, lost, or all backlinks and associated metrics for a specified domain, subdomain, or webpage. It supports advanced filtering, custom grouping, and pagination to help analyze a target's backlink profile.

---

### Method, Endpoint, and Constraints
* **HTTP Method:** `POST`
* **Endpoint:** `https://api.dataforseo.com/v3/backlinks/backlinks/live`
* **Rate Limits:** 
  * Maximum 2,000 API calls per minute.
  * Maximum 30 simultaneous open requests.
* **Payload Constraints:** 
  * All POST data must be base-JSON encoded in UTF-8.
  * Array offset maximum is `20,000` (use `search_after_token` to retrieve deeper results).

---

### Important Parameters

#### Request Parameters
* **`target`** *(string, Required)*: The target domain, subdomain, or webpage. Domains/subdomains must be sent without `https://` or `www.`; absolute URLs must include the protocol.
* **`mode`** *(string, Optional)*: Grouping behavior. Accepted values: `as_is` (default), `one_per_domain`, or `one_per_anchor`.
* **`custom_mode`** *(object, Optional)*: Enables advanced grouping. Requires a nested `field` value (e.g., `"anchor"`, `"domain_from"`) and a limit `value` (numeric range `1` to `1000`). If specified, `mode` is ignored.
* **`limit`** *(integer, Optional, Default: `100`)*: The maximum number of results to return. Range: `1` to `1000`.
* **`filters`** *(array, Optional)*: Up to 8 filtering conditions using logical operators (`and`, `or`) and comparison operators (e.g., `=`, `>`, `like`, `regex`).
* **`search_after_token`** *(string, Optional)*: Token utilized for pagination beyond the first `20,000` records to prevent timeouts.

#### Response Parameters
* **`search_after_token`** *(string)*: A unique token returned in the response body to request the subsequent batch of historical backlink data.
* **`items`** *(array)*: Contains backlink metadata including `domain_from`, `url_from`, `url_to`, `rank` (the passed PageRank metric), `dofollow` status, and semantic HTML location of the anchor.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
